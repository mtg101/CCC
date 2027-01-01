# Week 1 · micro:bits: micro:bit to Pico
## Traffic lights, with a function
Start here's red LED, back in, and two more. The Python editor: https://python.microbit.org/

**You need:** [red, amber and green LEDs, and 3 resistors](../BOM.md#2-lights-and-resistors), and [jumper wires](../BOM.md#1-the-board-and-wires). Each part links to where to buy one, to build it at home.

![Wiring diagram: jumper wires from pins 0, 1 and 2 to the red, amber and green LEDs' long legs, and from 0V to the minus line. Each LED's short leg has a resistor up to the minus line.](../diagrams/traffic_lights.png)

1. **Build:** take the knob, the RGB LED and their wires out (keep 0V to the **− line**). Put the red LED back as in Start here: long leg in **h3**, short leg in **h4**, a resistor from **i4** to the **− line**, and pin **0** → **j3**. Then add **amber** in h10 and h11, and **green** in h16 and h17. Resistors from **i11** and **i17** up to the **− line**. Pin **1** → **j10**, pin **2** → **j16**.
2. **Code:** a function again, like the knob's `colour`: this one sets all three lights, then waits:

```python
from microbit import *

def lights(red, amber, green, wait):
    pin0.write_digital(red)
    pin1.write_digital(amber)
    pin2.write_digital(green)
    sleep(wait)

while True:
    lights(1, 0, 0, 3000)
    lights(1, 1, 0, 1000)
    lights(0, 0, 1, 3000)
    lights(0, 1, 0, 1000)
```

UK traffic lights go **red** → **red and amber** → **green** → **amber**. One function, four lines, and it reads like the real thing.

- `red`, `amber`, `green` and `wait` are its four **parameters**, in that order: `lights(1, 1, 0, 1000)` is red and amber on, green off, for a second.
- Want the amber to last longer? Change the numbers in the calls. Want to add a light? Change the function, once, and every call gets it.

---

Done? Go back to the tab with [Week 1's page](../week_1.md) for the next one: [a crossing button](w1_crossing.md).
