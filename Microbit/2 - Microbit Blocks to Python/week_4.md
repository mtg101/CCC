# micro:bit Blocks to Python
## Week 4: Loops Save Typing
Week 4 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb2-4](https://mtg101.github.io/CCC/mb2-4)** ([TV version](https://mtg101.github.io/CCC/mb2-4/tv))

How every class works, how to flip between Blocks and Python, and how to ask for help: [the course page](students.md). Stuck on a name? The [cheat sheet](cheatsheet.md) has blocks, Python and JavaScript side by side.

One line of a loop can do the work of loads of blocks.

### Quick win: light up a row, one LED at a time

```python
for x in range(5):
    led.plot(x, 2)
    basic.pause(200)
```

Flip to Blocks. Now light up **every** LED, row by row, with a loop inside a loop:

```python
for y in range(5):
    for x in range(5):
        led.plot(x, y)
        basic.pause(100)
```

How long would that take to build in blocks?

### Change it
- Make it go right to left (hint: `led.plot(4 - x, 2)`)
- Use `led.unplot` to make one dot move across, instead of a line
- Put it inside `basic.forever` so it never stops
- Fill the screen in columns instead of rows

### Then: lists make tunes
A list is lots of values in one variable. These are notes (262 is middle C):

```python
notes = [262, 294, 330, 349, 392, 440, 494, 523]

def on_button_pressed_a():
    for note in notes:
        music.play_tone(note, 300)
input.on_button_pressed(Button.A, on_button_pressed_a)
```

Change the numbers to write your own tune. Want it backwards? Add `notes.reverse()`.

### Challenge
- Traffic lights on the screen: top row red, middle row amber, bottom row green. `def row_on(y):` with a loop inside makes your own command to light a whole row.
- Make a list of icons, and loop through it for an animation
- `#` starts a comment: words for humans that the micro:bit ignores. Add comments to explain your code to your family.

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

[← Week 3](week_3.md) · [All weeks](students.md) · [Week 5 →](week_5.md)
