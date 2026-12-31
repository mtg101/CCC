# Week 6 · micro:bits: Blocks to Python
## Build and tune your detector
A **detector** is a micro:bit that shows how strong a beacon's radio signal is: the stronger, the closer you are. Make it on your pair's second micro:bit, as a **New project** in https://python.microbit.org/ (on its **Home** page: **New project**, then **Create**). You need a beacon to test it on: if you haven't made yours, [make your beacon](w6_beacon.md) first.

Nobody knows how far radio reaches in our rooms until it's measured, so **you** measure it, and choose the numbers your detector uses. That's what engineers do: test the real thing, then tune it.

Build it a step at a time, and test each step on your own beacon before the next. The simulator can't show distance: test on real micro:bits.

![The treasure hunt: a hidden beacon sends radio beeps; the detector shows a bigger number the closer you get.](../ideas/treasure_hunt.png)

### Step 1: how strong is the signal?
`radio.receive_full()` gives you the message, **how strong the signal was**, and the time it arrived. Strength is a minus number: closer to 0 means stronger (about -40 right next to it), and further below 0 means weaker (about -100 far away). Change the `7` to your own beacon's group number for now, so you can test on it.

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

**How it works, in one line:** each time a beep arrives, `strength` is how loud it was, and that's the number you see. That's all you need for the hunt.

<details>
<summary><b>How every line works</b> (click to expand)</summary>

- **`details = radio.receive_full()`** asks the radio: "has a message arrived?" Messages wait in a queue until you ask. If one has, `details` holds **three things together**: the message, its strength and its time. (Three things in round brackets, like the light strip's colours: a **tuple**.) If not, it holds **`None`**: Python's word for "nothing".
- **`if details:`** means "if there's something in `details`". `None` counts as false, so the indented lines are skipped and the loop goes round again. A message counts as true. So this `if` asks: something, or nothing? Without the `if`, the next line would break every time no message had arrived (most of the time: the beacon only beeps once a second).
- **`message, strength, time = details`** unpacks the three things into three variables, in order. You only need `strength`.
- **Why not check the message?** On your group number, the only micro:bit sending is your beacon, so every message is a beep: you don't need to read it. (And `receive_full()` gives you the message as raw radio bytes, not the word `"beep"`: [challenge 4](w6_challenges.md) shows how to turn it back into words.)
- **`sleep(50)`** waits a moment, then the loop asks again: 20 times a second, so a beep never waits long.

</details>

[Send your code](../week_6.md#send-it-to-your-microbit) to the micro:bit, battery pack on. **Predict first:** when you walk away from your beacon, will the number go up or down? Test it: walk the detector away from your beacon, then back. Watch the number change. Nothing shows? Check the beacon's animation is playing, and both have the same group number. It's slow to read, and a bit behind (the beacon's messages pile up while the number scrolls): Step 4 fixes that.

### Step 2: smooth it out
Stand still and watch: the number jumps about, even when nothing moves. Smooth it by taking the **average** of the last 3 readings, with a list. Before the `while True:`, add:

```python
readings = []
```

Then, just after `message, strength, time = details`, pushed in as far as that line:

```python
        readings.append(strength)
        if len(readings) > 3:
            readings.pop(0)
        strength = sum(readings) // len(readings)
```

`readings = []` goes **before** the loop, so the list starts empty once and then keeps its readings: inside the loop, it would be emptied every time round. `append` adds to the end of the list, `pop(0)` takes the oldest one off the front (it's item 0!), and `sum` adds them all up. `//` divides and throws away the remainder. `len(readings)` is how many there are, so you divide by that: at the start, there are fewer than 3. [Send your code to the micro:bit](../week_6.md#send-it-to-your-microbit) again, stand still: steadier?

### Step 3: measure it
Now find out what the numbers really are, in **our** rooms. Leave your beacon on a table in the classroom. Take the detector to each place below (outside the classroom, follow the hunt's rules on [Week 6's page](../week_6.md)), stand still for a few seconds, and write down the number it settles on (on paper):

| Where | Strength |
|---|---|
| Right next to the beacon | |
| The other side of the classroom | |
| At the classroom door | |
| In the next room | |
| As far away as you're allowed to go | |

Then **add your numbers to the class board**: an assistant will draw this table on the whiteboard. Are other pairs' numbers the same as yours? What could make them different?

### Step 4: warmer, colder
A scrolling number is slow to read while you walk. Turn the strength into a **level from 0 to 9**, and show that instead. Your measurements choose the two numbers: `NEAR` is your "right next to it" number (that shows 9), and `FAR` is your "as far away as you're allowed" one (that shows 0). Before the `while True:`, add these, with **your** numbers:

```python
NEAR = -46   # your "right next to it" number: shows 9
FAR = -100   # your "as far as you're allowed" number: shows 0
```

(Names in CAPITALS are a Python habit for numbers you set once, at the top, and don't change while it runs.) Then put these lines in place of `display.scroll(strength)`, pushed in as far as the line they replace:

```python
        level = (strength - FAR) * 9 // (NEAR - FAR)
        level = min(9, max(0, level))
        display.show(level)
```

The first line works out how far your strength is between `FAR` and `NEAR`, as a number from 0 to 9. `max(0, level)` gives whichever is bigger, `0` or `level`, so it's never below 0. `min(9, ...)` gives whichever is smaller, so it's never above 9. [Send your code to the micro:bit](../week_6.md#send-it-to-your-microbit) again: you should see a single digit that goes up as you walk closer.

**Predict first:** look at your table. What level from 0 to 9 do you think it'll show at the classroom door?

**Test it:** walk back to each place you measured. Does it show about the level you'd expect? Does it hit 9 too soon, when you're still across the room? Then make `NEAR` closer to 0 (try -40). Does it stay at 0 in the next room? Then make `FAR` further below 0. Change one number at a time, and test again.

### Step 5: a pulse, so you know it's still listening
The beacon beeps once a second, and your detector only changes its number when one arrives. If the beacon stops (a flat battery, or you're out of range), the number just stays there, and you'd never know it's old. So make the lights **pulse**: bright when a beep arrives, then down to about half. No pulse? Nothing's arriving.

Before the `while True:` (functions go above the loop, which never ends), add a function that turns every bright light down:

```python
def dim():
    for x in range(5):
        for y in range(5):
            if display.get_pixel(x, y) == 9:
                display.set_pixel(x, y, 4)   # about half as bright
```

`x` goes across and `y` goes down, so the two loops visit all 25 lights. `get_pixel` reads how bright a light is (0 to 9), and `set_pixel` changes it. Then after `display.show(level)`, pushed in as far:

```python
        sleep(150)
        dim()
```

[Send your code to the micro:bit](../week_6.md#send-it-to-your-microbit) again. Every second the number flashes bright, then dims. Switch the beacon off: the pulses stop.

### Step 6: beep closer
Find it with your ears as well as your eyes: add `import music` at the top, and this line just after `display.show(level)` (before the `sleep(150)`, so it beeps while the number's bright):

```python
        music.pitch(200 + level * 100, 50)
```

The first number is the note (higher numbers are higher notes: 200 at level 0, up to 1100 at 9), and `50` is how long, in milliseconds: a short blip.

[Send your code to the micro:bit](../week_6.md#send-it-to-your-microbit) again. The closer you get, the higher the beep.

### Ready for the hunt
Walk to the other side of the classroom and back. Does the level go down, then up again, with a pulse every second? Then you're ready: go back to the tab with [Week 6's page](../week_6.md) for the hunt. (For the hunt, you change the group number to the other pair's.) After the first hunt, tune it again: did 9 mean "it's right here"?

---

[← Week 6](../week_6.md)
