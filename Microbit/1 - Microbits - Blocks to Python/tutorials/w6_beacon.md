# Week 6 · micro:bits: Blocks to Python
## Make your beacon
The **beacon** is your pair's treasure: a micro:bit that sends a radio beep, over and over, for the other pair's detector to find. Radio can't be seen or heard, so your beacon shows it on its lights: each time it sends a beep, a little animation plays. We've made a radio tower sending out waves; then you design your own.

Make it on one of your pair's micro:bits, as a **New project** in https://python.microbit.org/ (on its **Home** page: **New project**, then **Create**). First, ask an assistant for your pair's **radio group number**.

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
    display.show(beep, delay=100, wait=False)
    sleep(1000)
```

- **`radio.on()`** switches the radio on: it's off until you ask, to save battery. **`group=7`** is a **setting by name** (the setting's name, `=`, its value): only micro:bits on the same group hear each other. You'll see more settings like this below: `delay=100` and `wait=False`.
- **`#`** starts a comment: a note for you. Python ignores the rest of that line.
- Each picture is **one string over five lines**: strings written next to each other, inside the brackets, join into one. Splitting it into rows lets you see the picture.

An `Image` is the 25 lights, a row at a time from the top, with a `:` after each row. Each number is how bright that light is, from `0` (off) to `9` (brightest): look at the `9`s in `tower` and you can see the tower. `beep` is a **list** of images, and `display.show` plays a list like a cartoon, one picture every 100 milliseconds.

**How often does it beep?** Each time round the loop it sends one beep, starts the waves, and then `sleep(1000)` waits 1000 milliseconds (a second) before the next one: **one beep a second**. `wait=False` plays the waves **in the background**, so the program doesn't wait for them: the `sleep` alone decides how often it beeps, and the animation just plays along.

**Predict first:** look at the `9`s in `wave1` and `wave2`, the way you found the tower. What do you think each picture will look like? Draw them on paper if you like.

Try it in the simulator, then [send it to your micro:bit](../week_6.md#send-it-to-your-microbit) and put the battery pack on.

### Step 2: make it your own
**Two minutes only, for now:** swap in the two built-in pictures below, then go on to your detector. The detector, the measuring and the hunt come first. Come back and design your own while the other pair is hiding, or after the hunt.

**Your turn:** design your own animation for when it beeps. No code to copy this time: you write the pictures yourself. Draw it first on squared paper: 5 squares by 5, a number from 0 to 9 in each. Some ideas:
- a ripple that starts as one light in the middle and grows out to the edges
- a lighthouse beam that sweeps round
- your pair's initials, flashing
- a heart that beats

Make an `Image` for each picture, and put them in the `beep` list in the order they play. Quickest of all: the built-in images. In place of the `display.show` line:

```python
    display.show([Image.HEART_SMALL, Image.HEART], delay=150, wait=False)
```

**Keep it short:** under half a second (like 4 pictures of 100 milliseconds) looks like a beep, and it must finish before the next beep starts it again. Leave the `sleep` at 1000: fewer beeps make the detector slower to change as you walk.

**Stuck?** Ask your partner first, then an assistant.

[Send your code to the micro:bit](../week_6.md#send-it-to-your-microbit) again. Next: [build your detector](w6_detector.md), on your other micro:bit.

---

[← Week 6](../week_6.md)
