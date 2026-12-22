# Week 6 · micro:bits: Blocks to Python
## Finished code: Radio Treasure Hunt
> **Only for a class you missed, or to play with at home.** In class, don't copy and paste: you learn by typing the code and fixing it. Stuck? Ask an assistant.

Every program from Week 6's tutorials, finished, ready to copy and paste. (Not the challenges: they're yours to work out.)

**How to use it:**
1. Open the micro:bit Python editor, https://python.microbit.org/, and start a **New project** (on its **Home** page: **New project**, then **Create**).
2. Click in the code, select it all (**Ctrl+A**) and paste over it (**Ctrl+V**).
3. Try it in the simulator, then [send it to your micro:bit](../week_6.md#send-it-to-your-microbit).

### The beacon
From: [its tutorial](w6_beacon.md)

```python
from microbit import *
import radio

radio.on()
radio.config(group=7)   # your pair's number

tower = Image("00000:"
              "00000:"
              "00900:"
              "00900:"
              "09990")
wave1 = Image("00000:"
              "09090:"
              "00900:"
              "00900:"
              "09990")
wave2 = Image("90009:"
              "04040:"
              "00900:"
              "00900:"
              "09990")
beep = [wave1, wave2, tower]

while True:
    radio.send("beep")
    display.show(beep, delay=100, wait=False)
    sleep(1000)
```

### Your turn: your own animation (one answer: yours can be different)
From: [its tutorial](w6_beacon.md)

```python
from microbit import *
import radio

radio.on()
radio.config(group=7)   # your pair's number

tower = Image("00000:"
              "00000:"
              "00900:"
              "00900:"
              "09990")
wave1 = Image("00000:"
              "09090:"
              "00900:"
              "00900:"
              "09990")
wave2 = Image("90009:"
              "04040:"
              "00900:"
              "00900:"
              "09990")
beep = [wave1, wave2, tower]

while True:
    radio.send("beep")
    display.show([Image.HEART_SMALL, Image.HEART], delay=150, wait=False)
    sleep(1000)
```

### Your detector, finished (Steps 1 to 6)
From: [its tutorial](w6_detector.md). Needs a beacon (The beacon, above) on another micro:bit, with the same group number. Change NEAR and FAR to your own measurements.

```python
from microbit import *
import radio
import music

radio.on()
radio.config(group=7)   # your beacon's number to test; the other pair's to hunt

readings = []
NEAR = -46   # your "right next to it" number: shows 9
FAR = -100   # your "as far as you're allowed" number: shows 0
def dim():
    for x in range(5):
        for y in range(5):
            if display.get_pixel(x, y) == 9:
                display.set_pixel(x, y, 4)   # about half as bright
while True:
    details = radio.receive_full()
    if details:
        message, strength, time = details
        readings.append(strength)
        if len(readings) > 3:
            readings.pop(0)
        strength = sum(readings) // len(readings)
        level = (strength - FAR) * 9 // (NEAR - FAR)
        level = min(9, max(0, level))
        display.show(level)
        music.pitch(200 + level * 100, 50)
        sleep(150)
        dim()
    sleep(50)
```

### Tests that check your code for you
From: [its tutorial](w6_tests.md)

```python
from microbit import *
NEAR = -46   # your "right next to it" number: shows 9
FAR = -100   # your "as far as you're allowed" number: shows 0

def level_for(strength):
    level = (strength - FAR) * 9 // (NEAR - FAR)
    return min(9, max(0, level))

assert level_for(FAR) == 0          # as far as you're allowed: 0
assert level_for(NEAR) == 9         # right next to it: 9
assert level_for(FAR - 50) == 0     # even further: never less than 0
assert level_for(NEAR + 10) == 9    # even closer: never more than 9
print("All tests passed")
```

---

Back to [Week 6's page](../week_6.md).
