# Week 5 · micro:bits: Blocks to Python
## The light strip, in Python
There's one strip between two today: share it with the person next to you, and take turns. Editor: https://python.microbit.org/

### Clip it on
The same way as in Week 2: **pin 0** to **yellow**, **3V** to **red**, **GND** to **black** (more in the [light strip guide](../christmas_lights.md#wiring-it-up)).

![Wiring diagram: crocodile clips from the micro:bit's pin 0 to the strip cable's yellow wire, 3V to red, and GND to black. A white wire, if there is one, isn't used.](../diagrams/xmas_microbit_power.png)

### Code it
In MicroPython, each light is a list item holding (red, green, blue). **Keep the numbers at 40 or less**: that's bright enough, and safe for the micro:bit's power.

```python
from microbit import *
import neopixel

np = neopixel.NeoPixel(pin0, 8)

def fill(colour):
    for i in range(len(np)):
        np[i] = colour
    np.show()

while True:
    fill((40, 0, 0))   # red
    sleep(500)
    fill((0, 0, 40))   # blue
    sleep(500)
```

`fill` is **your own function**: you made up its name and what it does, and now you can use it as many times as you like.

### Change it
- Write a function `chase(colour)` that lights one light at a time along the strip.
- Or `twinkle()`, that lights a random light (`random.randint(0, 7)`, with `import random` at the top).
- **Challenge:** button A and B change between your patterns. Keep whole-strip flashes slower than 3 a second (a `sleep` of 300 or more).
- **Sound and lights together?** Sound comes out of pin 0 as well as the speaker, which upsets the strip. Add `pin=None` to keep sound on the speaker only: `music.play(music.NYAN, pin=None)`.

---

Done? Go back to the tab with [Week 5's page](../week_5.md), and pick something from **More**.
