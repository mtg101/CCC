# micro:bits: Python Inventors
## Week 2: Knobs and Colours
Week 2 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-inv-2](https://mtg101.github.io/CCC/mb-inv-2)** ([TV version](https://mtg101.github.io/CCC/mb-inv-2/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

Last week your pins were on (1) or off (0). Today they go in between, from **0** to **1023**, and you mix any colour you like.

### Quick win: the knob on a bar graph
![Wiring diagram: the red LED on pin 0. A knob (potentiometer) with its three legs in f19, f21 and f23. 3V to j19, pin 1 to j21 (the middle leg), and a short wire from j23 to the minus line.](diagrams/knob.png)

1. **Build:** keep the red LED on pin 0 (take amber, green and the button out). Push the knob's three legs into **f19**, **f21** and **f23**. **3V** → **j19**, pin **1** → **j21** (the middle leg), and a short wire from **j23** to the **− line**.
2. **Code:**

```python
def on_forever():
    knob = pins.analog_read_pin(AnalogPin.P1)
    led.plot_bar_graph(knob, 1023)
basic.forever(on_forever)
```

3. In the simulator, drag pin 1 to try it. Then download, and turn your knob: the bar graph follows it!

`knob` is a **variable**: a name for a number. Here it's whatever the knob says, from 0 to 1023.

### Main build: a dimmer, then any colour
1. **A dimmer:** add a line inside `on_forever`, and the knob sets the LED's brightness:

```python
    pins.analog_write_pin(AnalogPin.P0, knob)
```

2. **Now the RGB LED.** It's three tiny LEDs in one: **r**ed, **g**reen and **b**lue. Take out the red LED, its resistor and the pin 0 wire. Leave the knob in.

![Wiring diagram: an RGB LED with its four legs in d8 to d11, in the order red, minus (the longest), green, blue. Pin 13 to j8, pin 14 to j10 and pin 15 to j11, each with a resistor jumping the gap to the colour's leg. A short wire from a9 to the bottom minus line, and a long one joining the bottom minus line to the top one. The knob is still on pin 1.](diagrams/rgb_knob.png)

3. **Build:** the RGB LED's legs in **d8** to **d11**: red, then **−** (the longest leg), then green, then blue. A resistor from each colour's line across the gap: **h8** to **e8**, **h10** to **e10**, **h11** to **e11**. Pins **13**, **14** and **15** → **j8**, **j10** and **j11**. A short wire from **a9** to the bottom **− line**, and a long one joining the two − lines.
4. **Code:** a function that sets all three colours at once:

```python
def colour(red, green, blue):
    pins.analog_write_pin(AnalogPin.P13, red)
    pins.analog_write_pin(AnalogPin.P14, green)
    pins.analog_write_pin(AnalogPin.P15, blue)

def on_forever():
    knob = pins.analog_read_pin(AnalogPin.P1)
    colour(knob, 0, 1023 - knob)
basic.forever(on_forever)
```

Turn the knob: red fades to purple, then blue. `1023 - knob` goes **down** as the knob goes **up**, so one colour fades out as the other fades in.

**This is how every colour screen works.** Every dot on a phone, laptop or TV is three tiny lights, red, green and blue, and how much of each it shows makes every colour you see.

### Change it
- Try `colour(1023, 1023, 0)`, `colour(1023, 0, 1023)`, and all three at 1023. What colours do you get?
- Make the knob fade from green to red instead.
- Find your favourite colour, and write down its three numbers.

### Challenge
- A **mood light:** press **A** for a random colour, with `randint(0, 1023)` for each of the three.
- A **rainbow:** a `for` loop that slowly fades red to green to blue, with no knob.
- A **traffic light in one LED:** your Week 1 `lights` sequence, using `colour()` instead. What's amber?

### Download it to your micro:bit
Try your code in the simulator first, then:
1. Plug the USB cable into the micro:bit, in its slot on the breakout board.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is running on the real micro:bit, and your circuit!
4. Changed your code? Download it again.

### Before you go
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, or copy the **link** onto paper. It opens in MakeCode at home, no account needed. More: [Keeping your projects](../saving.md).

---

[← Week 1](week_1.md) · [All weeks](students.md) · [Week 3 →](week_3.md)
