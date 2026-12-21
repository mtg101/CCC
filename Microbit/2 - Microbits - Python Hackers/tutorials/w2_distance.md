# Week 2 · micro:bits: Python Hackers
## How far away? A parking sensor
Keep the screen in, and add the distance sensor. The Python editor: https://python.microbit.org/

**You need:** the [distance sensor](../BOM.md#5-sensors), and [jumper wires](../BOM.md#1-the-board-and-wires). Each part links to where to buy one, to build it at home.

![Wiring diagram: the screen as before in f24 to f27. The distance sensor stands up in f10 to f13 (VCC, TRIG, ECHO, GND), facing out over the bottom half. A wire from i25 to j10, pin 1 to j11, pin 2 to j12, and the breakout's second 0V pin to j13.](../diagrams/distance_screen.png)

A **distance sensor** works like a bat: it sends out a click of sound too high for you to hear (**ultrasound**), and times how long the echo takes to come back. Parking sensors on cars, automatic doors and robots all do this.

![The distance sensor clicks out a ping of ultrasound towards your hand, and times how long the echo takes to come back. Twice as long means twice as far.](../ideas/echo.png)

1. **Build:** leave the screen in. **Read the labels on the sensor's pins:** the order here is VCC, TRIG, ECHO, GND. Push its pins into **f10** to **f13**, standing up, its two "eyes" facing out over the bottom of the breadboard.
2. A wire from **i25** to **j10** (VCC): the sensor shares the screen's 3V. Pin **1** → **j11** (TRIG), pin **2** → **j12** (ECHO), and the breakout's second **0V** pin → **j13** (GND).
3. **Code:** you time the echo yourself:

```python
from microbit import *
from machine import time_pulse_us
from utime import sleep_us
import oled

def distance():
    pin1.write_digital(1)
    sleep_us(10)
    pin1.write_digital(0)
    echo = time_pulse_us(pin2, 1, 30000)
    if echo < 0:
        return 0
    return echo // 58

while True:
    cm = distance()
    oled.clear()
    oled.text("Distance: " + str(cm) + " cm", 0, 0)
    oled.show()
    sleep(200)
```

Move your hand towards it and away. Try a book, a wall, a jumper: which echo best? It reads **0** when no echo comes back (too far, or something soft and fluffy).

- **How it works:** pin 1 tells the sensor "ping!" for 10 **micro**seconds (millionths of a second: `sleep_us`). The sensor holds pin 2 on until the echo comes back, and `time_pulse_us` times how long it was on, in microseconds. No echo within 30,000 (three hundredths of a second)? It gives back a number below 0, and `distance()` says 0.
- **Why 58?** Sound goes about 1 cm in 29 microseconds. The ping goes there **and back**, so every 58 microseconds of echo is 1 cm away.
- `from machine import time_pulse_us` takes just one tool out of the `machine` module, so you can call it by its own name.

**Make it a parking sensor:** add `import music` at the top, and this inside the loop, after the screen. The closer you get, the higher the beep:

```python
    if cm > 0 and cm < 30:
        music.pitch(1000 - cm * 25, 60, pin=None)
```

### Make it your own driver
Your `distance()` function is a **driver**: it knows how to talk to the sensor (ping, then time the echo), so the rest of your program only asks "how far?". Put it in a file of its own, and any program can `import` it, just like `oled`.

![A driver talks to the part, so your program doesn't have to: your program says oled.text("Hi"), the driver oled.py turns the words into dots and sends them the screen's way, and "Hi" appears on the screen. Below, where drivers come from: built into MicroPython (import neopixel for light strips, and music, radio, speech), a MakeCode extension (the light strip in Blocks to Python, Week 2), or a file in your project (oled, ir and cards in the starter, or one you write yourself).](../ideas/drivers.png)

1. Click **Project** on the left, then **Create file**. Call it `distance` (the editor adds the `.py`), and click **Create**. The new file opens.
2. Replace `# Your new file!` with the driver. It's your `distance()`, renamed `read`, with what it needs at the top:

```python
from microbit import *
from machine import time_pulse_us
from utime import sleep_us

def read():
    pin1.write_digital(1)
    sleep_us(10)
    pin1.write_digital(0)
    echo = time_pulse_us(pin2, 1, 30000)
    if echo < 0:
        return 0
    return echo // 58
```

3. Click **back to the main code** at the top, and make `main.py` this. It's much shorter now: it only says what it wants.

```python
from microbit import *
import oled
import distance

while True:
    cm = distance.read()
    oled.clear()
    oled.text("Distance: " + str(cm) + " cm", 0, 0)
    oled.show()
    sleep(200)
```

4. [Send it](../week_2.md#send-it-to-your-microbit). It works just as before.

- **`import distance`** finds your file by its name, and **`distance.read()`** is the file's name, a dot, then the function: just like `oled.show()`. **"No module named distance"?** Check the file's called exactly `distance`, under **Project**.
- **Where drivers come from** (the picture): some are built into MicroPython, like `neopixel` for the light strip in Blocks to Python. In MakeCode, a driver is an **extension** you add. Ours, and yours, are files in the project. However it arrives, your program just imports it and calls its functions.
- **Read ours:** the editor locks the starter's drivers, so nobody breaks one by accident (it calls them "third-party modules"). Read them here instead: [oled.py](../drivers/oled.py), [robot.py](../drivers/robot.py) and [ir.py](../drivers/ir.py), each under 200 lines. Whoever writes a driver reads the part's **datasheet**, its maker's instructions, to find out what it expects.

When it works, **take the distance sensor and its wires out** (keep the screen in): the controller needs those holes. Put the sensor back in the box carefully. Next week you'll meet another one: on the front of a robot, its eyes.

---

Done? Go back to the tab with [Week 2's page](../week_2.md) for the next one: [build a game controller](w2_controller.md).
