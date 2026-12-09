# micro:bit Blocks to Python
## Week 6: Real Python
Week 6 of 6. No blocks today! The micro:bit Python editor: https://python.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb2-6](https://mtg101.github.io/CCC/mb2-6)** ([TV version](https://mtg101.github.io/CCC/mb2-6/tv))

How every class works, how to flip between Blocks and Python, and how to ask for help: [the course page](students.md). Stuck on a name? The [cheat sheet](cheatsheet.md) has blocks, Python and JavaScript side by side.

Today you use the same Python that grown-up programmers use on the micro:bit, with no blocks to fall back on.

### Quick win: your shake dice again, in MicroPython
Open https://python.microbit.org/ and type:

```python
from microbit import *
import random

while True:
    if accelerometer.was_gesture('shake'):
        display.show(random.randint(1, 6))
    sleep(100)
```

### Same ideas, different names
Compare it with your Week 1 dice:
- `from microbit import *` and `import random`: here you ask for things before you use them
- No `on_gesture`. A `while True:` loop keeps checking instead
- `display.show` instead of `basic.show_number`, and `sleep` instead of `basic.pause`

Every library names things its own way, and programmers look things up all the time. Look in the [cheat sheet](cheatsheet.md#micropython-week-6-pythonmicrobitorg) or the editor's **Reference** tab.

### Change it
- Button A shows a heart: `if button_a.was_pressed():` and `display.show(Image.HEART)`
- Scroll your name with `display.scroll("...")`
- Rebuild your Week 3 step counter (no `global` needed!)

### Then: make anything
Rebuild something from the course in MicroPython, or invent your own:
- The radio messenger: `import radio`, `radio.on()`, `radio.config(group=7)`, `radio.send("hi")`, `radio.receive()`
- The thermometer: `temperature()`
- A tune: `import music`, then `music.play(music.NYAN)`

Show your family what you made when they pick you up!

### Send it to your micro:bit
Try your code in the editor's simulator first, then:
1. Plug your micro:bit into the laptop with the USB cable.
2. Click **Send to micro:bit**. The first time, pick your micro:bit from the list. It's slow the first time, because it puts MicroPython onto your micro:bit.
3. Watch the light on the back flash. Now your Python is on the real micro:bit!
4. Plug in the battery pack, unplug the cable, and try it.
5. Changed your code? Send it again.

**Send to micro:bit** doesn't work? Click **Save** instead, and drag the file it downloads onto the **MICROBIT** drive.

---

[← Week 5](week_5.md) · [All weeks](students.md)
