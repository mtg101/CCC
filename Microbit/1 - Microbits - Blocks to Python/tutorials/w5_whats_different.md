# Week 5 · micro:bits: Blocks to Python
## What's different from MakeCode
You'll make a button program in MicroPython: press A, and a heart shows. Editor: https://python.microbit.org/

The Python in Weeks 3 and 4 was **MakeCode's** Python, made to match its blocks. Today's is **MicroPython**, which is much closer to the Python people use on laptops. The shape is the same: indents (lines pushed in), `if`, `for`, variables, lists and `def`. Three things are different.

![python.microbit.org's simulator: button A pressed, and the loop has shown a heart.](../images/week_5/button_heart.png)

### First, a look round the editor
![The python.microbit.org editor, with its parts numbered: 1 Home (your projects) at the top, 2 Reference and 3 API down the left, 4 your code in the middle, 5 the simulator and its ▶ button top right, 6 the sensors under it, and 7 the Send to micro:bit button at the bottom](../images/week_5/editor.png)

- **Reference**, on the left: everything the micro:bit can do, with examples you can drag into your code.
- **The simulator**, on the right: press **▶** to run your code. The sliders under it pretend to be the sensors.
- **Type a dot** (`display.`) and a list pops up of what comes next, like MakeCode's in Week 3.
- **Red squiggles** mean a bug: hover over one to read what's wrong.

Want more? The [full tour](w5_editor.md) is in **More**.

### 1. Ask for things before you use them
`from microbit import *` at the top gets you the micro:bit's screen, buttons and sensors. Extras need asking for too: `import speech`, `import music`, `import radio`, `import random`. Each is a **module**, built into MicroPython: no extensions to add. Some are **drivers**, code that talks to a part for you: `music` drives the speaker, and `neopixel` drives the light strip.

### 2. No "on button pressed": a loop that keeps checking
In MakeCode, you wrote a `def`, then a line that said when to run it, and MakeCode watched the button for you. Here's a button program in MakeCode's Python (just read this one, don't type it):

```python
def on_button_pressed_a():
    basic.show_icon(IconNames.HEART)
input.on_button_pressed(Button.A, on_button_pressed_a)
```

MicroPython has no "when this happens". Your program runs from top to bottom, and then it's finished. (That's why your own functions, and anything that sets things up, go **above** the `while True:` loop: the loop never ends, so nothing under it would ever run.) So to react to a button, you write a **loop** that keeps checking, many times a second. Here's the same program in MicroPython. Start a **New project** in https://python.microbit.org/ (on its **Home** page: **New project**, then **Create**), delete what's there, and type it in:

```python
from microbit import *

while True:
    if button_a.was_pressed():
        display.show(Image.HEART)
    sleep(100)
```

- **`while True:`** runs the pushed-in lines over and over, forever (like MakeCode's **forever**).
- **`button_a.was_pressed()`** asks "has A been pressed since I last asked?". If it has, the lines under the `if` run.
- **`sleep(100)`** waits a tenth of a second, then the loop goes round and checks again.

**Test it:** press **▶** on the simulator, then click its **A** button. A heart? It works. An error instead? Check the line it names for a typo, a missing `:` or a line not pushed in.

**Predict first:** add `display.scroll("Hi")` on a new line at the very bottom, under the loop and not pushed in. When do you think it'll scroll? Press **▶** and see, then take that line out again.

**Try it:** add button B, with its own `if button_b.was_pressed():` inside the same loop, showing a different picture. Then shaking: `if accelerometer.was_gesture('shake'):` (`'shake'` and `"shake"` are the same: Python lets you use either kind of quote, as long as both ends match). Everything your program reacts to goes in the one loop, with an `if` for each.

### 3. Different names
MakeCode and MicroPython use different names for the same things:

| MakeCode Python | MicroPython |
|---|---|
| `basic.show_string("Hi")` | `display.scroll("Hi")` |
| `basic.show_number(7)` | `display.show(7)` (a long number: `display.scroll(1234)`) |
| `basic.show_icon(IconNames.HEART)` | `display.show(Image.HEART)` |
| `basic.pause(500)` | `sleep(500)` |
| `randint(1, 6)` | `random.randint(1, 6)` (with `import random`) |
| `input.temperature()` | `temperature()` |

Programmers look things up all the time: use the [cheat sheet](../cheatsheet.md#micropython-weeks-5-and-6-pythonmicrobitorg) or the editor's **Reference** tab.

---

Done? Go back to the tab with [Week 5's page](../week_5.md) for the next one: [a talking magic 8-ball](w5_talking_8ball.md).
