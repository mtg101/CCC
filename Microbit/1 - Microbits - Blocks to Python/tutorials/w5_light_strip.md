# Week 5 · micro:bits: Blocks to Python
## The light strip, in Python
Make a strip of 30 coloured lights flash red and blue, then your own patterns. A new program, in https://python.microbit.org/. There's one strip between two: share it with the person next to you, and take turns.

### Clip it on
Three crocodile clips: the micro:bit's **pin 0** to the **green** wire, **3V** to **red**, **GND** to **white**, on the JST lead plugged onto the strip (more in the [light strip guide](../christmas_lights.md#wiring-it-up)).

![Wiring diagram: a JST lead plugged onto the strip, and crocodile clips from the micro:bit's pin 0 to its green wire, 3V to red, and GND to white.](../diagrams/xmas_microbit_power.png)

### Code it
Delete what's in the editor and type this in. `np` is the strip: light 0 is `np[0]`, and each light holds three numbers, (red, green, blue). **Keep the numbers at 40 or less**: that's bright enough, and safe for the micro:bit's power.

```python
from microbit import *
import neopixel

np = neopixel.NeoPixel(pin0, 30)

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

`fill` is **your own function**: a few lines with a name you made up (after `def`), that run whenever you use the name. Here it's used twice. It goes above the `while True:`, like everything that sets things up: the loop never ends, so nothing under it would run.
- **`(40, 0, 0)`** is a colour: three numbers kept together in round brackets (programmers say a **tuple**). That's why `fill((40, 0, 0))` has two lots of brackets: the outer ones hold what you hand to `fill`, and the inner ones are the colour.
- **`for i in range(len(np))`:** `len(np)` is how many lights there are (30), so `i` goes 0, 1, 2... up to 29: every light in turn.
- **`import neopixel`** brings in the strip's **driver**: code that knows how to talk to the chip on each light. It sends each light's colour as 24 on-and-off pulses, 800,000 a second: far too fast to do yourself. In Week 2, MakeCode needed it added as an **extension**; MicroPython has it built in, so one line does it, and you only say the colours.
- **`np.show()`:** changing `np` doesn't light anything yet. You set all 30, then `np.show()` lights them all at once.
- **`#`** starts a **comment**: a note for people reading the code. Python ignores everything after it on that line.

[Send it to your micro:bit](../week_5.md#send-it-to-your-microbit), with the strip clipped on. It should flash red, then blue. Nothing lights? Check each clip is on the right wire and gripping the metal.

### Change it
- Write a function `chase(colour)` that lights one light at a time along the strip.
- Or `twinkle()`, that lights a random light (`random.randint(0, 29)`, with `import random` at the top).
- **Challenge:** button A and B change between your patterns. Keep whole-strip flashes slower than 3 a second (a `sleep` of 300 or more).
- **Sound and lights together?** Sound comes out of pin 0 as well as the speaker, which upsets the strip. Add `pin=None` to keep sound on the speaker only: `music.play(music.NYAN, pin=None)`. (`pin=None` is a **setting by name**: the setting's name, `=`, then its value. `None` is Python's word for "nothing": no pin.)

---

Done? Go back to the tab with [Week 5's page](../week_5.md), and pick something from **More**.
