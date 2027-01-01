# Week 2 · micro:bits: micro:bit to Pico
## Words and numbers
Keep the screen in from Start here. The Python editor: https://python.microbit.org/

![The screen as a dashboard: Temp: 21 C, Light: 120, Tilt: -40, from three of the micro:bit's own sensors.](../ideas/screen_dashboard.png)

Show three of the micro:bit's own sensors at once, each with a label, like a car's dashboard:

```python
from microbit import *
import oled

while True:
    oled.clear()
    oled.text("Temp: " + str(temperature()) + " C", 0, 0)
    oled.text("Light: " + str(display.read_light_level()), 0, 10)
    oled.text("Tilt: " + str(accelerometer.get_x()), 0, 20)
    oled.show()
    sleep(500)
```

- **Clear, draw, show:** like rubbing out a whiteboard, writing on it, then turning it round for everyone to see. Draw first and show once, and the screen never flickers half-drawn.
- The screen is **128** dots across and **64** down. Each line of letters is 8 dots tall, so `0`, `10` and `20` down puts the three lines under each other with a gap.
- `"Temp: "` is a **string**: text, in quotes. `temperature()` is a **number**.
- `str()` turns the number into text, and `+` joins the bits of text together. Python won't join text and a number without it. Try taking `str()` out, and run it in the simulator: what does **Show serial** say?

### What's a driver?
`import oled` brings in the screen's **driver**: code that knows how to talk to the screen (turning your words into dots, and sending them the screen's way), so your program only says what it wants.

![A driver talks to the part, so your program doesn't have to: your program says oled.text("Hi"), the driver oled.py turns the words into dots and sends them the screen's way, and "Hi" appears on the screen. Below, where drivers come from: built into MicroPython (import neopixel for light strips, and music, radio, speech), a MakeCode extension (the light strip in Blocks to Python, Week 2), or a file in your project (oled, ir and robot in the starter, or one you write yourself).](../ideas/drivers.png)

- **Where drivers come from** (the picture): some are built into MicroPython, like `neopixel` for the light strip in Blocks to Python. In MakeCode, a driver is an **extension** you add. Ours are files in the project. However it arrives, your program just imports it and calls its functions.
- **Read ours:** the editor locks the starter's drivers, so nobody breaks one by accident (it calls them "third-party modules"). Read them here instead: [oled.py](../drivers/oled.py), [robot.py](../drivers/robot.py) and [ir.py](../drivers/ir.py), each under 200 lines. Whoever writes a driver reads the part's **datasheet**, its maker's instructions, to find out what it expects.

---

Done? Go back to the tab with [Week 2's page](../week_2.md) for the next one: [build a game controller](w2_controller.md).
