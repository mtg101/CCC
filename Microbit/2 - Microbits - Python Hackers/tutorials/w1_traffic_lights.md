# Week 1 · micro:bits: Python Hackers
## Traffic lights, with a function
Add two more LEDs to your blinking red one. The Python editor: https://python.microbit.org/

![Wiring diagram: jumper wires from pins 0, 1 and 2 to the red, amber and green LEDs' long legs, and from 0V to the minus line. Each LED's short leg has a resistor up to the minus line.](../diagrams/traffic_lights.png)

1. **Build:** add **amber** in h10 and h11, and **green** in h16 and h17. Resistors from **i11** and **i17** up to the **− line**. Pin **1** → **j10**, pin **2** → **j16**.
2. **Code:** setting three pins every time is a lot of typing. So make your own command, a **function**, that sets all three lights and waits:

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

- `def` makes the function, and goes **above** the loop: Python reads from the top, so it has to know `lights` before the loop uses it.
- `red`, `amber`, `green` and `wait` are its **parameters**: the numbers you hand it each time, in that order.

---

Done? Go back to the tab with [Week 1's page](../week_1.md) for the next one: [a crossing button](w1_crossing.md).
