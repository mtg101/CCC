# Week 2 · micro:bits: Python Hackers
## Build a game controller
MakeCode: https://makecode.microbit.org/

![The finished game controller: the screen, and four buttons across the middle gap, wired to pins 13, 14, 15 and 16, with short wires from their other sides to the minus line.](../diagrams/controller.png)

Every games controller is just buttons, each wired to its own pin. Build one with four, like arrow keys.

1. **Build:** leave the screen in (the distance sensor's out). Four buttons across the middle gap, each with its legs in rows **e** and **f**: **left** in columns **2** and **4**, **up** in **7** and **9**, **down** in **12** and **14**, **right** in **17** and **19**. Press them firmly in.

   ![Step 1 of 3: the screen as before, and four buttons across the middle gap: left in columns 2 and 4, up in 7 and 9, down in 12 and 14, right in 17 and 19.](../diagrams/controller_step1.png)

2. Pin **13** → **j2** (left), pin **14** → **j7** (up), pin **15** → **j12** (down), pin **16** → **j17** (right).

   ![Step 2 of 3: pin 13 to j2, pin 14 to j7, pin 15 to j12 and pin 16 to j17, one wire to each button. The screen's wires are faded: they're already in.](../diagrams/controller_step2.png)

3. A short wire from the other side of each button to the **− line**: **j4**, **j9**, **j14** and **j19**. Then the breakout's second **0V** pin → the **− line**.

   ![Step 3 of 3: short wires from j4, j9, j14 and j19 to the top minus line, and the breakout's second 0V pin to the minus line. This is the finished controller.](../diagrams/controller_step3.png)

4. **Code:** test every button before you make a game with them:

```python
OLED.init(128, 64)
for p in [DigitalPin.P13, DigitalPin.P14, DigitalPin.P15, DigitalPin.P16]:
    pins.set_pull(p, PinPullMode.PULL_UP)

def pressed(pin):
    return pins.digital_read_pin(pin) == 0

def on_forever():
    if pressed(DigitalPin.P13):
        basic.show_arrow(ArrowNames.WEST)
    elif pressed(DigitalPin.P14):
        basic.show_arrow(ArrowNames.NORTH)
    elif pressed(DigitalPin.P15):
        basic.show_arrow(ArrowNames.SOUTH)
    elif pressed(DigitalPin.P16):
        basic.show_arrow(ArrowNames.EAST)
    else:
        basic.clear_screen()
basic.forever(on_forever)
```

Press each button: the micro:bit shows its arrow. One doesn't? Circuit or code: check that button's two wires, hole by hole.

- **Pull up**, like the crossing button last week: each pin reads **1**, and **0** while you press.
- `pressed()` is your own function that **returns** an answer, `True` or `False`, so `if pressed(DigitalPin.P13):` reads like English.

---

Done? Go back to the tab with [Week 2's page](../week_2.md) for the next one: [an Etch-a-Sketch](w2_etch_a_sketch.md).
