# Week 5 · micro:bits: Blocks to Python
## A tiny screen
**Only if the club's kit has a tiny screen today: ask an assistant or the teacher first.** `print`, but on a real screen the size of a stamp: your name on it, then a graph that draws itself as you turn a knob. It's built on a **breadboard**, a board full of holes that holds parts and wires. The Python editor: https://python.microbit.org/

![Wiring diagram: a micro:bit plugged into a breakout board above a breadboard. A small screen with its four pins in f24 to f27, labelled GND, VCC, SCL and SDA, showing "Hello!". 3V to the top plus line and 0V to the top minus line; a short wire from the plus line to j25 and one from j24 to the minus line; pin 19 to j26 and pin 20 to j27. A knob with its three legs in f5, f7 and f9: a short wire from the plus line to j5, pin 1 to j7 (the middle leg), and a short wire from j9 to the minus line.](../diagrams/screen_knob.png)

**You need:** one of the club's breadboards, with its box of wires; a **tiny screen** (a small board with four pins); and, for Step 3, a **knob**.

### Step 1: build it
<details>
<summary><b>Is your breakout a small green board, plugged into the breadboard itself? Build it this way instead</b> (click to expand)</summary>

The club has two kinds of breadboard. On this one, the micro:bit stands in a small green **breakout** that sits across the gap in the middle of the breadboard. Each of its pins is joined to the line of holes beside its name (**P8** is pin 8): above the breakout, holes **g** to **j**; below it, holes **a** to **d**.

1. Push the breakout into the breadboard across the middle gap, in columns **2** to **12**, with **3V** in column 2 on the **f** side. Push the micro:bit into its slot, lights facing the 3V side.
2. The screen's four pins go in **a14** to **a17**, at the bottom edge. **Read the labels on its pins:** ours go GND, VCC, SCL, SDA. If yours are in a different order, **stop and ask**: GND and VCC swapped can break it.
3. Six wires:
   - **j2** (3V's line) → the **+ line** at the top, and **j12** (GND's line) → the **− line** at the top.
   - A long wire from the **+ line**, over the gap, to **e15** (VCC, the screen's power), and a short one from **b12** (GND's line, below the breakout) to **b14** (GND).
   - **d3** (pin 19's line) → **d16** (SCL) and **c2** (pin 20's line) → **c17** (SDA): the two wires the micro:bit talks to the screen along.
4. **Read the names on your breakout:** every wire below starts in the line of holes beside its pin's name. If a name isn't where the picture has it, follow the name, not the hole number.

![Step 1 of 2: a green breakout across the middle gap of a breadboard, in columns 2 to 12. The screen's four pins in a14 to a17, labelled GND, VCC, SCL and SDA. A wire from j2 (3V's line) to the top plus line, one from j12 (GND's line) to the top minus line, a long wire from the plus line over the gap to e15, a short wire from b12 (GND's line) to b14, one from d3 (pin 19's line) to d16 and one from c2 (pin 20's line) to c17.](../diagrams/screen_knob_plug_step1.png)

Then carry on from Step 2.
</details>

1. Push your micro:bit into the slot on the breadboard's **breakout board**, lights facing you. Every pin has its own metal pin, with its number under it. (GND is called **0V** on this board.)
2. **Find the holes:** every hole has a name, a letter and a number, like **f24**. Each numbered line of five holes (f to j) is joined inside. The long **+ line** and **− line** along the top edge are each joined all the way along.
3. The screen's four pins go in **f24** to **f27**, the screen lying over the bottom half. **Read the labels on its pins:** ours go GND, VCC, SCL, SDA. If yours are in a different order, **stop and ask**: GND and VCC swapped can break it.
4. Six wires:
   - **3V** → the **+ line**, and **0V** → the **− line**.
   - A short wire from the **+ line** to **j25** (VCC, the screen's power), and one from **j24** (GND) to the **− line**.
   - Pin **19** → **j26** (SCL) and pin **20** → **j27** (SDA): the two wires the micro:bit talks to the screen along.

   ![Step 1 of 2: the screen's four pins in f24 to f27. 3V to the top plus line, 0V to the top minus line, a short wire from the plus line to j25, a short wire from j24 to the minus line, pin 19 to j26 and pin 20 to j27.](../diagrams/screen_knob_step1.png)

### Step 2: your name on it
The micro:bit doesn't know how to talk to this screen. So you give it a **driver**: code somebody's already written that does know. You've used one today: the light strip's, `import neopixel`. The screen's is called `oled`, and it comes in a **starter** project.

1. **Get the starter:** download **[the starter](https://mtg101.github.io/CCC/code/hackers.hex)** (a file called `hackers.hex`). In the editor, click **Home** at the top, then **Import**, and pick `hackers.hex` (it's in **Downloads**). It opens as a project called **hackers**.
2. Take out the code that's there, and type this, with your own name:

```python
from microbit import *
import oled

oled.clear()
oled.text("Sam", 0, 0, size=2)
oled.show()
```

3. [Send it to your micro:bit](../week_5.md#send-it-to-your-microbit). **Did it work?** Your name, in big letters. (The simulator has no screen: it prints `Screen: Sam` under the micro:bit instead. Click **Show serial** to see it.)
   - **Nothing on the screen?** Check the six wires against the picture, one at a time.
   - **An error about `oled`?** You're not in the starter: do number 1 again.

- **Clear, draw, show:** like rubbing out a whiteboard, writing on it, then turning it round for everyone to see. Nothing appears until `oled.show()`.
- `0, 0` is where the words start: how far across, then how far down. The screen is **128** dots across and **64** down. Try `oled.text("Hello", 0, 30)` on a new line above `oled.show()`.
- `size=2` is big letters. Take it out for small ones.

### Step 3: a graph that draws itself
<details>
<summary><b>On the small green breakout? Wire the knob this way instead</b> (click to expand)</summary>

1. The knob's three legs go in **f22**, **f24** and **f26**.
2. Three wires: a short one from the **+ line** to **j22**. **i4** (pin 1's line) → **i24** (the knob's middle leg). A short one from **j26** to the **− line**.

![Step 2 of 2: the screen and its wires as before, faded. New: the knob's three legs in f22, f24 and f26, a short wire from the top plus line to j22, a wire from i4 (pin 1's line) to i24 (the middle leg), and a short wire from j26 to the top minus line.](../diagrams/screen_knob_plug_step2.png)

Then carry on from number 3 below: the code is the same.
</details>

1. The knob's three legs go in **f5**, **f7** and **f9**.
2. Three wires: a short one from the **+ line** to **j5**. Pin **1** → **j7** (the knob's middle leg). A short one from **j9** to the **− line**.

   ![Step 2 of 2: the screen and its wires as before, faded. New: the knob's three legs in f5, f7 and f9, a short wire from the plus line to j5, pin 1 to j7 (the middle leg), and a short wire from j9 to the minus line.](../diagrams/screen_knob_step2.png)

3. A knob isn't on or off: the micro:bit reads it as a number from **0** to **1023**. Change your program to this:

```python
from microbit import *
import oled

x = 0
oled.clear()
while True:
    knob = pin1.read_analog()
    y = 63 - knob // 16
    oled.pixel(x, y)
    oled.show()
    x = x + 1
    if x > 127:
        x = 0
        oled.clear()
    sleep(50)
```

4. **Predict first:** what will it draw if you leave the knob alone? If you turn it slowly up? If you wiggle it?
5. [Send it](../week_5.md#send-it-to-your-microbit), and turn the knob while it draws.

- `oled.pixel(x, y)` lights one dot: `x` across, `y` down.
- `x = x + 1` moves one dot to the right every time round the loop. At the right-hand edge (`x > 127`), it wipes the screen and starts again from the left.
- `knob // 16` is a division that throws away the remainder: it squashes 0 to 1023 into 0 to 63, the screen's height.
- `63 -` turns it upside down. On a screen, 0 is the **top**, so without it your graph would go down when the knob goes up.

**That's a real instrument:** a heart monitor in a hospital draws its line exactly like this, one dot at a time, from a sensor.

### Change it
- **Faster, slower:** change `sleep(50)`. What's the fastest it can go?
- **Graph something else:** swap the knob for one of the micro:bit's own sensors. `display.read_light_level()` goes from 0 to 255, so divide by 4, not 16. Or `microphone.sound_level()`.
- **A label:** put `oled.text("Knob", 0, 0)` after each `oled.clear()`.
- **A dashboard:** show three sensors at once, with labels. Python Hackers' [Words and numbers](../../2%20-%20Microbits%20-%20Python%20Hackers/tutorials/w2_words_and_numbers.md) page shows how.

**Before you go:** take the parts and wires out, and give them and the breadboard back to an assistant.

---

Done? Go back to the tab with [Week 5's page](../week_5.md) and try **More**.
