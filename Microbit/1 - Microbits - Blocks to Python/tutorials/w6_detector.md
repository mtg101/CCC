# Week 6 · micro:bits: Blocks to Python
## Build your detector
A **detector** is a micro:bit that shows how strong a beacon's radio signal is: the stronger, the closer you are. Make it on your pair's second micro:bit, as a new program in https://python.microbit.org/. You need a beacon to test it on: if you haven't made yours, do [Start here: the beacon](../week_6.md#start-here-the-beacon) first.

Build it a step at a time, and test each step on your own beacon before the next. The simulator can't show distance: test on real micro:bits.

![The treasure hunt: a hidden beacon sends radio beeps; the detector shows a bigger number the closer you get.](../ideas/treasure_hunt.png)

### Step 1: how strong is the signal?
`radio.receive_full()` gives you the message, **how strong the signal was**, and the time it arrived. Strength is a minus number from about -40 (right next to it) down to about -100 (far away). Change the `7` to your own beacon's group number for now, so you can test on it.

```python
from microbit import *
import radio

radio.on()
radio.config(group=7)   # your beacon's number to test; the other pair's to hunt

while True:
    details = radio.receive_full()
    if details:
        message, strength, time = details
        display.scroll(strength)
    sleep(50)
```

[Send it](../week_6.md#send-it-to-your-microbit) to the micro:bit, battery pack on. Test it: walk the detector away from your beacon, then back. Watch the number change. Nothing shows? Check the beacon's showing its heart, and both have the same group number. It's slow to read, and a bit behind: the beacon's messages pile up while the number scrolls. The next step fixes that.

### Step 2: warmer, colder
A scrolling number is slow to read while you walk. Turn the strength into a **level from 0 to 9**, and show that instead. Put these lines in place of `display.scroll(strength)`, pushed in as far as the line they replace:

```python
        level = (strength + 100) // 6
        level = min(9, max(0, level))
        display.show(level)
```

-100 gives 0, and -46 or stronger gives 9. `//` divides and throws away the remainder. `min` and `max` keep the level from going below 0 or above 9. [Send it](../week_6.md#send-it-to-your-microbit) again: you should see a single digit that goes up as you walk closer.

**Change it:** the 100 and the 6 decide how far away 0 and 9 are. Hide the beacon in the next room: does the level still change? Change the numbers until 9 means "it's right here".

### Step 3: smooth it out
Signal strength jumps about, even when you stand still. Smooth it by taking the **average** of the last 5 readings, with a list. Before the `while True:`, add:

```python
readings = []
```

Then, just after `message, strength, time = details`, pushed in as far as that line:

```python
        readings.append(strength)
        if len(readings) > 5:
            readings.pop(0)
        strength = sum(readings) // len(readings)
```

`append` adds to the end of the list, `pop(0)` takes the oldest one off the front (it's item 0!), and `sum` adds them all up.

**Change it:** average 10 readings instead of 5. Is it smoother? Is it slower to change?

### Step 4: beep closer
Find it with your ears as well as your eyes: add `import music` at the top, and after `display.show(level)`:

```python
        music.pitch(200 + level * 100, 50)
```

[Send it](../week_6.md#send-it-to-your-microbit) again. The closer you get, the higher the beep.

### Test it before the hunt
Walk to the other side of the classroom and back. Does the level go down, then up again? Then you're ready: go back to the tab with [Week 6's page](../week_6.md) for the hunt. (For the hunt, you change the group number to the other pair's.)
