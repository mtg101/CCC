# Python Inventors
## Week 6: Real MicroPython
Week 6 of 6. No MakeCode today! The micro:bit Python editor: https://python.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb4-6](https://mtg101.github.io/CCC/mb4-6)** ([TV version](https://mtg101.github.io/CCC/mb4-6/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

Today you use **MicroPython**, the Python that grown-up programmers use on the micro:bit, and on lots of other little computers too. No blocks to flip back to, and no MakeCode: just you and the code.

### Quick win: the colour knob, in MicroPython
Wire up the RGB LED and the knob, like Week 2:

![Wiring diagram: an RGB LED with its four legs in d8 to d11, in the order red, minus (the longest), green, blue. Pin 13 to j8, pin 14 to j10 and pin 15 to j11, each with a resistor jumping the gap to the colour's leg. A short wire from a9 to the bottom minus line, and a long one joining the bottom minus line to the top one. The knob is on pin 1.](../3%20-%20Microbit%20Inventors/diagrams/rgb_knob.png)

Open https://python.microbit.org/, delete the code that's there, and type:

```python
from microbit import *

while True:
    knob = pin1.read_analog()
    pin13.write_analog(knob)
    pin15.write_analog(1023 - knob)
    sleep(20)
```

Send it to your micro:bit (see the bottom of this page), and turn the knob: red to purple to blue, like Week 2.

**The editor's simulator doesn't know about your breadboard,** so send your code to the real micro:bit to try it.

### Same ideas, different names
Compare it with Week 2's colour knob:
- `from microbit import *` at the top: you ask for things before you use them.
- `while True:` instead of `basic.forever`. It's a loop that never ends.
- `pin1.read_analog()` instead of `pins.analog_read_pin(AnalogPin.P1)`, and `sleep` instead of `basic.pause`.

Every library names things its own way. Programmers look things up all the time: the editor's **Reference** tab is where to look.

### Main build: pick a gadget, and build it in MicroPython
Rebuild something from the course, or invent your own. Some names you'll need:

| To do this | Type this |
|---|---|
| LED on pin 0 on or off | `pin0.write_digital(1)` or `0` |
| How bright, or how much of a colour | `pin13.write_analog(512)` (0 to 1023) |
| Read the knob | `pin1.read_analog()` |
| Read your button on pin 8 | `pin8.set_pull(pin8.PULL_UP)` once at the top, then `pin8.read_digital() == 0` means pressed |
| The micro:bit's buttons | `button_a.was_pressed()` |
| A picture | `display.show(Image.HEART)` |
| A random number | `import random` at the top, then `random.randint(0, 1023)` |
| A beep | `import music` at the top, then `music.pitch(880, 200)` |

Ideas:
- **Mood lamp:** press **A** for a random colour on the RGB LED.
- **Traffic lights:** Week 1's sequence on the RGB LED, with a crossing button on pin 8.
- **A safe:** turn the knob to the secret number, press your button, and get a tick or a cross.

### Change it
When it works, make it better: a sound, a picture on the micro:bit's screen, a setting you change with the knob.

### Show your family
At pickup, show your family your gadget, and tell them it's written in the same Python real programmers use.

### What's next?
MicroPython runs on lots of little computers. The same code works on a **Raspberry Pi Pico**, and robots that drive, follow lines and see walls (with the same distance sensor you used in Week 3) can be programmed in it too. Ask a helper about our future robotics course!

### Send it to your micro:bit
1. Plug the USB cable into the micro:bit, in its slot on the breakout board.
2. Click **Send to micro:bit**. The first time, pick your micro:bit from the list. It's slow the first time, because it puts MicroPython onto your micro:bit.
3. Watch the light on the back flash. Now your MicroPython is running on the real micro:bit!
4. Changed your code? Send it again.

**Send to micro:bit** doesn't work? Click **Save** instead, and drag the file it downloads onto the **MICROBIT** drive.

---

[← Week 5](week_5.md) · [All weeks](students.md)
