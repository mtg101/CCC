# Week 2 · micro:bits: Python Hackers
## How far away? A parking sensor
Keep the screen in, and add the distance sensor. MakeCode: https://makecode.microbit.org/

![Wiring diagram: the screen as before in f24 to f27. The distance sensor stands up in f10 to f13 (VCC, TRIG, ECHO, GND), facing out over the bottom half. A wire from i25 to j10, pin 1 to j11, pin 2 to j12, and the breakout's second 0V pin to j13.](../diagrams/distance_screen.png)

A **distance sensor** works like a bat: it sends out a click of sound too high for you to hear (**ultrasound**), and times how long the echo takes to come back. Parking sensors on cars, automatic doors and robots all do this.

![The distance sensor clicks out a ping of ultrasound towards your hand, and times how long the echo takes to come back. Twice as long means twice as far.](../ideas/echo.png)

1. **Build:** leave the screen in. **Read the labels on the sensor's pins:** the order here is VCC, TRIG, ECHO, GND. Push its pins into **f10** to **f13**, standing up, its two "eyes" facing out over the bottom of the breadboard.
2. A wire from **i25** to **j10** (VCC): the sensor shares the screen's 3V. Pin **1** → **j11** (TRIG), pin **2** → **j12** (ECHO), and the breakout's second **0V** pin → **j13** (GND).
3. **Code:** click **Extensions**, search **sonar**, and add it. Then:

```python
OLED.init(128, 64)

def on_forever():
    distance = sonar.ping(DigitalPin.P1, DigitalPin.P2, PingUnit.CENTIMETERS)
    OLED.clear()
    OLED.write_string_new_line("Distance: " + str(distance) + " cm")
    basic.pause(200)
basic.forever(on_forever)
```

Move your hand towards it and away. Try a book, a wall, a jumper: which echo best? It reads **0** when no echo comes back (too far, or something soft and fluffy).

**Make it a parking sensor:** add this inside the loop, after the screen. The closer you get, the higher the beep:

```python
    if distance > 0 and distance < 30:
        music.play_tone(1000 - distance * 25, music.beat(BeatFraction.SIXTEENTH))
```

When it works, **take the distance sensor and its wires out** (keep the screen in): the controller needs those holes. Put the sensor back in the box carefully: it's back in Week 4 as a burglar's tripwire.

---

Done? Go back to the tab with [Week 2's page](../week_2.md) for the next one: [build a game controller](w2_controller.md).
