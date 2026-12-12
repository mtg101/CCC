# micro:bits: Python Inventors
## Week 4: A Screen Full of Words
Week 4 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-inv-4](https://mtg101.github.io/CCC/mb-inv-4)** ([TV version](https://mtg101.github.io/CCC/mb-inv-4/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

The micro:bit's screen is 25 lights. Today you add a real screen, 128 dots across and 64 down, and make a dashboard: words and numbers together, like real programs show.

### Quick win: say hello
A helper has already fitted pins 19 and 20 on your breakout: the screen needs those two.

![Wiring diagram: the micro:bit in the Kitronik breakout. 0V to j24 (the screen's GND), 3V to j25 (VCC), pin 19 to j26 (SCL) and pin 20 to j27 (SDA). The screen's pins are in f24 to f27, with the screen lying over the bottom half of the breadboard.](diagrams/oled.png)

1. **Build:** take everything else off the breadboard. **Read the labels on your screen's pins first:** the order here is GND, VCC, SCL, SDA. If yours is different, ask a helper: GND and VCC the wrong way round can break the screen.
2. Push the screen's pins into **f24** to **f27**. **0V** → **j24** (GND), **3V** → **j25** (VCC), pin **19** → **j26** (SCL), pin **20** → **j27** (SDA).
3. **Code:** click **Extensions**, search **oled**, and add **SSD1306_OLED**. Then:

```python
OLED.init(128, 64)
OLED.write_string_new_line("Hello!")
```

4. Download it. **The simulator won't show the screen,** so download after every change this week.

### Main build: a dashboard
Put the knob back from Week 2 (on pin 1: **3V** → **j19**, pin **1** → **j21**, **j23** → the **− line**, with its legs in **f19**, **f21** and **f23**). Now show three things at once, each with a label:

```python
OLED.init(128, 64)

def on_forever():
    knob = pins.analog_read_pin(AnalogPin.P1)
    OLED.clear()
    OLED.write_string_new_line("Knob: " + str(knob))
    OLED.write_string_new_line("Temp: " + str(input.temperature()) + " C")
    OLED.write_string_new_line("Light: " + str(input.light_level()))
    basic.pause(500)
basic.forever(on_forever)
```

- `"Knob: "` is a **string**: text, in quotes. `knob` is a **number**.
- `str(knob)` turns the number into text, and `+` joins the bits of text together. Python won't join text and a number without it. Try taking `str()` out and see what MakeCode says.

### Change it
- Add a fourth line: how long the micro:bit's been on, `input.running_time() // 1000`, in seconds.
- Cover the micro:bit's light sensor (the LED screen) with your hand. Which number changes?
- Show **"Too hot!"** when the temperature is over 25 (use `if`).

### Challenge
- Draw the knob as a bar: `OLED.draw_line(0, 50, knob // 8, 50)`. Why divide by 8? (Hint: the screen is 128 dots across.)
- A **stopwatch:** **A** starts it, **B** stops it, and the screen shows the time.
- Draw a picture with `OLED.draw_rectangle()` and `OLED.draw_circle()`: x goes from 0 to 127, y from 0 to 63.

### Download it to your micro:bit
1. Plug the USB cable into the micro:bit, in its slot on the breakout board.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is running on the real micro:bit, and your circuit!
4. Changed your code? Download it again.

### Before you go
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, or copy the **link** onto paper. It opens in MakeCode at home, no account needed. More: [Keeping your projects](../saving.md).

---

[← Week 3](week_3.md) · [All weeks](students.md) · [Week 5 →](week_5.md)
