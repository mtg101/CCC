# micro:bit Blocks to Python
## Week 1: Same Code, Three Languages
Week 1 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb2-1](https://mtg101.github.io/CCC/mb2-1)** ([TV version](https://mtg101.github.io/CCC/mb2-1/tv))

How every class works, how to flip between Blocks and Python, and how to ask for help: [the course page](students.md). Stuck on a name? The [cheat sheet](cheatsheet.md) has blocks, Python and JavaScript side by side.

You've made things with blocks. Today you find out the blocks were writing code for you the whole time.

### Quick win: a shake dice, then flip it
1. Start a **New Project**. Build the dice in blocks: **on shake** → **show number**, with **pick random 1 to 6** inside it.
2. Test it in the simulator: click **SHAKE** on the micro:bit on the left.
3. Now click **JavaScript** at the top, then its little dropdown arrow, and pick **Python**. You should see:

```python
def on_gesture_shake():
    basic.show_number(randint(1, 6))
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

That's the same program, written as Python!

### Change it
- In the Python, change `6` to `20`. Flip back to **Blocks**. What happened to the blocks?
- Change `SHAKE` to `LOGO_UP`. (Delete `SHAKE`, then type a dot after `Gesture` to see the choices.) How do you roll the dice now?
- Flip to **JavaScript**. Which bits look the same as Python? Which are different?

### Spot the block (in pairs)
One of you builds 3 or 4 blocks without showing the other, then flips to Python. The other says what the code does, then flips back to check.

### Challenge
- Add **on button A pressed** → **show icon**. Before you build the one for button B, guess what its Python will be.
- Make the dice show a picture for each number with **show leds**. What does that look like in Python?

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

[All weeks](students.md) · [Week 2 →](week_2.md)
