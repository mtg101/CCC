# Week 6 · micro:bits: Blocks to Python
## Make your beacon
The **beacon** is your pair's treasure: a micro:bit that sends a radio beep, over and over, for the other pair's detector to find. Radio can't be seen or heard, so your beacon shows it on its lights: each time it sends a beep, a little animation plays. We've made a radio tower sending out waves; then you design your own.

Make it on one of your pair's micro:bits, as a new program in https://python.microbit.org/. First, ask an assistant for your pair's **radio group number**.

![What you'll make: the beacon in the simulator, a radio tower on the lights sending out a wave each time it beeps.](../images/week_6/beacon.gif)

### Step 1: a beacon that beeps
Type this in, and change the `7` to your pair's group number:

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
    display.show(beep, delay=100)
```

An `Image` is the 25 lights, a row at a time from the top. Each number is how bright that light is, from `0` (off) to `9` (brightest): look at the `9`s in `tower` and you can see the tower. `beep` is a **list** of images, and `display.show` plays a list like a cartoon, one picture every 100 milliseconds. Each time round the loop it sends a beep, then plays the waves going out.

Try it in the simulator, then [send it to your micro:bit](../week_6.md#send-it-to-your-microbit) and put the battery pack on.

### Step 2: make it your own
Design your own animation for when it beeps. Draw it first on squared paper: 5 squares by 5, a number from 0 to 9 in each. Some ideas:
- a ripple that starts as one light in the middle and grows out to the edges
- a lighthouse beam that sweeps round
- your pair's initials, flashing
- a heart that beats

Make an `Image` for each picture, and put them in the `beep` list in the order they play. Quickest of all: the built-in images. In place of the `display.show` line:

```python
    display.show([Image.HEART_SMALL, Image.HEART], delay=150)
```

**Keep it short.** The beacon only sends its next beep once the animation's finished, so a long animation means fewer beeps, and a slower detector. Keep it under half a second: 3 pictures of 100 milliseconds, or 5 of 100 at the most.

[Send your code to the micro:bit](../week_6.md#send-it-to-your-microbit) again. Next: [build your detector](w6_detector.md), on your other micro:bit.

---

[← Week 6](../week_6.md)
