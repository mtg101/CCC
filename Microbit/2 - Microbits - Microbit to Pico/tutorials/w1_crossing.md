# Week 1 · micro:bits: micro:bit to Pico
## A crossing button
Keep your traffic lights in, and add a button. The Python editor: https://python.microbit.org/

**You need:** a [tall button](../BOM.md#3-buttons-and-a-knob), and a [jumper wire and a short wire](../BOM.md#1-the-board-and-wires). Each part links to where to buy one, to build it at home.

![Wiring diagram: the three traffic light LEDs as before, plus a button across the middle gap in e20, f20, e22 and f22. A jumper wire from pin 8 to j20, a short wire from j22 to the minus line, and 0V to the minus line.](../diagrams/crossing.png)

1. **Build:** the button across the middle gap, in **e20**, **f20**, **e22** and **f22**. Pin **8** → **j20**, and a short wire from **j22** to the **− line**.
2. **Code:** keep your `lights` function, and change the rest:

```python
from microbit import *
import music

def lights(red, amber, green, wait):
    pin0.write_digital(red)
    pin1.write_digital(amber)
    pin2.write_digital(green)
    sleep(wait)

pin8.set_pull(pin8.PULL_UP)

while True:
    lights(0, 0, 1, 0)
    if pin8.read_digital() == 0:
        lights(0, 1, 0, 2000)
        lights(1, 0, 0, 0)
        display.show(Image.STICKFIGURE)
        for i in range(5):
            music.pitch(880, 200, pin=None)
            sleep(300)
        display.clear()
        lights(1, 1, 0, 1000)
```

- **Pull up** means pin 8 reads **1** until you press the button, which joins it to 0V: then it reads **0**. So `== 0` means "pressed".
- `music.pitch(880, 200, pin=None)` beeps a note (880 vibrations a second) for 200 milliseconds. `pin=None` keeps the beep on the speaker only: without it, the sound comes out of pin 0 too, and your red LED flickers.
- **In the simulator,** pin 8 always reads 0 (it has no button there), so it acts as if the button's held down. Send it to your micro:bit to try it properly.

---

Done? Go back to the tab with [Week 1's page](../week_1.md) for the next one: [circuit or code?](w1_circuit_or_code.md).
