# Week 4 · micro:bits: Blocks to Python
## Loops and lists
Both of you in **Python** now: one types, the other checks every line, then swap. MakeCode: https://makecode.microbit.org/ · Stuck on a name? The [cheat sheet](../cheatsheet.md).

![A for loop in the simulator: the middle row of lights comes on one at a time, left to right.](../images/week_4/loop.gif)

Python really wins when you do the same thing lots of times. A **loop** does it for you.

### A loop
Start a **[New Project](https://makecode.microbit.org/)** and switch to **Python** (the switch at the top: if it says **JavaScript**, click the arrow ▾ and pick **Python**). Type this:

```python
for x in range(5):
    led.plot(x, 2)
    basic.pause(200)
```

**Predict first:** what do you think it'll do? How many lights will come on, and where? Then watch the simulator.

**What it means:** `range(5)` is the numbers 0, 1, 2, 3, 4 (five numbers, starting at 0, like a list's). The loop runs the pushed-in lines once for each, with `x` being that number. `led.plot(x, 2)` lights the LED `x` along from the left and `2` down from the top (both count from 0): so it lights the middle row, one LED at a time, like the picture above.

Flip to Blocks to see it.

### A loop through a list
A **list** holds lots of things, in order, under one name, in square brackets. Here's a tune as a list of notes (262 is middle C). Flip back to Python and type it underneath, then click **A** on the simulator to play it:

```python
notes = [262, 294, 330, 349, 392, 440, 494, 523]

def on_button_pressed_a():
    for note in notes:
        music.play_tone(note, 300)
input.on_button_pressed(Button.A, on_button_pressed_a)
```

`for note in notes:` takes each thing in the list, in order, and calls it `note` while the pushed-in lines run.

### Your turn: a list of names
No code to copy this time: write it yourself. Make a list of your friends' names (or your favourite foods), and when you press **B**, the micro:bit scrolls each one, in turn.

**Hint:** it's the tune's shape: a list, then a `for` loop through it inside a button's `def`, with `basic.show_string` from Week 3 instead of a note. (Stuck on the button lines? Flip to **Blocks**, drag in **on button B pressed**, and flip back.)

**Stuck?** Ask your partner first, then an assistant.

### Change it
- Light up **every** LED with a loop inside a loop. Hint: `for y in range(5):`, and inside it (pushed in further) `for x in range(5):`, and inside *that* `led.plot(x, y)`.
- Make a list of pictures, `pictures = [IconNames.HEART, IconNames.HAPPY, IconNames.DUCK]`, and loop through it for an animation: `for picture in pictures:`, and pushed in under it, `basic.show_icon(picture)`.

---

Done? Go back to the tab with [Week 4's page](../week_4.md) for the next one: the official [Poetry generator](https://microbit.org/projects/make-it-code-it/poetry-generator/), then [find the bugs, with the debugger](w4_debugger.md).
