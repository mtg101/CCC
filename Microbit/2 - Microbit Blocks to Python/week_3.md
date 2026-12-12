# micro:bit Blocks to Python
## Week 3: Keeping Score
Week 3 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb2-3](https://mtg101.github.io/CCC/mb2-3)** ([TV version](https://mtg101.github.io/CCC/mb2-3/tv))

How every class works, how to flip between Blocks and Python, and how to ask for help: [the course page](students.md). Stuck on a name? The [cheat sheet](cheatsheet.md) has blocks, Python and JavaScript side by side.

Today the micro:bit remembers things and makes decisions.

### Quick win: a step counter
Write it in Python (drag blocks in if you need help):

```python
steps = 0

def on_gesture_shake():
    global steps
    steps += 1
    basic.show_number(steps)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

Test it in the simulator, then download it, put the micro:bit in a pocket or sock, and walk round the room.

**What's `global`?** `steps` lives outside the `def`. `global steps` says "I mean *that* steps". Take it out and see what happens!

### Change it
- Make button A reset `steps` to 0
- Count down from 100 instead: "steps left to go"
- Show a trophy icon when you reach 50

### Then: a thermometer with opinions

```python
def on_forever():
    temp = input.temperature()
    if temp < 18:
        basic.show_string("COLD")
    elif temp < 24:
        basic.show_icon(IconNames.HAPPY)
    else:
        basic.show_string("HOT")
    basic.pause(1000)
basic.forever(on_forever)
```

In the simulator, drag the thermometer slider to test each one. Flip to Blocks: what did `elif` turn into?

### Challenge
- A night light: use `input.light_level()` (0 to 255) to light up all the LEDs when it's dark
- A countdown timer: press A, and the screen counts down from 10 seconds, then plays a tune (`input.running_time()` gives milliseconds)
- Flip your thermometer to JavaScript. Where did `elif` go?

### Download it to your micro:bit
Try your code in the simulator first, then:
1. Plug your micro:bit into the laptop with the USB cable.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is on the real micro:bit!
4. Plug in the battery pack, unplug the cable, and take it for a walk.
5. Changed your code? Download it again.

---

[← Week 2](week_2.md) · [All weeks](students.md) · [Week 4 →](week_4.md)
