# Week 1 · micro:bits: micro:bit to Pico
## A knob that mixes colours
The Python editor: https://python.microbit.org/

**You need:** a [knob](../BOM.md#3-buttons-and-a-knob), an [RGB LED and 3 resistors](../BOM.md#2-lights-and-resistors), and [jumper wires and short wires](../BOM.md#1-the-board-and-wires). Each part links to where to buy one, to build it at home.

![Wiring diagram: an RGB LED with its four legs in d8 to d11, in the order red, minus (the longest), green, blue. Pin 13 to j8, pin 14 to j10 and pin 15 to j11, each with a resistor jumping the gap to the colour's leg. A short wire from a9 to the bottom minus line, and a long one joining the bottom minus line to the top one. A knob with its three legs in f19, f21 and f23: 3V to j19, pin 1 to j21 (the middle leg), and j23 to the minus line.](../diagrams/rgb_knob.png)

So far your pins have been on (1) or off (0). Now they go in between, from **0** to **1023**, and you mix any colour you like with a **knob** and an **RGB LED**: three tiny lights in one, **r**ed, **g**reen and **b**lue.

1. **Build:** take Start here's red LED and its resistor out (keep 0V to the **− line**): they're back in the traffic lights next.
2. **The knob:** its three legs in **f19**, **f21** and **f23**. **3V** → **j19**, pin **1** → **j21** (the middle leg), and a short wire from **j23** to the **− line**.
3. **The RGB LED:** its legs in **d8** to **d11**: red, then **−** (the longest leg), then green, then blue. A resistor from each colour's line across the gap: **h8** to **e8**, **h10** to **e10**, **h11** to **e11**. Pins **13**, **14** and **15** → **j8**, **j10** and **j11**. A short wire from **a9** to the bottom **− line**, and a long one joining the two − lines.
4. **Code:** setting three pins every time is a lot of typing. So make your own command, a **function**, that sets all three colours at once:

```python
from microbit import *

def colour(red, green, blue):
    pin13.write_analog(red)
    pin14.write_analog(green)
    pin15.write_analog(blue)

while True:
    knob = pin1.read_analog()
    colour(knob, 0, 1023 - knob)
    print(knob)
    sleep(100)
```

5. Turn the knob: red fades to purple, then blue.

- `def` makes the function, called `colour`, and goes **above** the loop: Python reads from the top, so it has to know `colour` before the loop uses it.
- `red`, `green` and `blue` are its **parameters**: the numbers you hand it each time, in that order. `colour(knob, 0, 1023 - knob)` hands it three.
- `knob` is a **variable**: a name for a number. Here it's whatever the knob says, from 0 to 1023.
- `read_analog()` reads in between (0 to 1023), where `read_digital()` only reads 0 or 1. `write_analog()` is the same the other way: a light that's partly on.
- `1023 - knob` goes **down** as the knob goes **up**, so one colour fades out as the other fades in.
- `print(knob)` sends the number to the laptop: leave the cable in, click **Show serial** under the simulator, and watch it change as you turn the knob. It's the same `print` as in Blocks to Python: make the program tell you what it's doing. You'll use it all course.

**This is how every colour screen works.** Every dot on a phone, laptop or TV is three tiny lights, red, green and blue, and how much of each it shows makes every colour you see.

---

Done? Go back to the tab with [Week 1's page](../week_1.md) for the next one: [traffic lights](w1_traffic_lights.md).
