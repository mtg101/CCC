# Week 2 · micro:bits: Python Hackers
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

---

Done? Go back to the tab with [Week 2's page](../week_2.md) for the next one: [how far away?](w2_distance.md).
