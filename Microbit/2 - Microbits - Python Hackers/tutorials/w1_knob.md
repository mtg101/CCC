# Week 1 · micro:bits: Python Hackers
## A knob that mixes colours
MakeCode: https://makecode.microbit.org/

![Wiring diagram: an RGB LED with its four legs in d8 to d11, in the order red, minus (the longest), green, blue. Pin 13 to j8, pin 14 to j10 and pin 15 to j11, each with a resistor jumping the gap to the colour's leg. A short wire from a9 to the bottom minus line, and a long one joining the bottom minus line to the top one. A knob with its three legs in f19, f21 and f23: 3V to j19, pin 1 to j21 (the middle leg), and j23 to the minus line.](../diagrams/rgb_knob.png)

So far your pins have been on (1) or off (0). Now they go in between, from **0** to **1023**, and you mix any colour you like with a **knob** and an **RGB LED**: three tiny lights in one, **r**ed, **g**reen and **b**lue.

1. **Build:** take the traffic lights, their resistors and the button out (keep 0V to the **− line**).
2. **The knob:** its three legs in **f19**, **f21** and **f23**. **3V** → **j19**, pin **1** → **j21** (the middle leg), and a short wire from **j23** to the **− line**.
3. **The RGB LED:** its legs in **d8** to **d11**: red, then **−** (the longest leg), then green, then blue. A resistor from each colour's line across the gap: **h8** to **e8**, **h10** to **e10**, **h11** to **e11**. Pins **13**, **14** and **15** → **j8**, **j10** and **j11**. A short wire from **a9** to the bottom **− line**, and a long one joining the two − lines.
4. **Code:** a function that sets all three colours at once:

```python
def colour(red, green, blue):
    pins.analog_write_pin(AnalogPin.P13, red)
    pins.analog_write_pin(AnalogPin.P14, green)
    pins.analog_write_pin(AnalogPin.P15, blue)

def on_forever():
    knob = pins.analog_read_pin(AnalogPin.P1)
    colour(knob, 0, 1023 - knob)
    serial.write_value("knob", knob)
basic.forever(on_forever)
```

5. Turn the knob: red fades to purple, then blue. (In the simulator, drag pin 1 to turn it.)

- `knob` is a **variable**: a name for a number. Here it's whatever the knob says, from 0 to 1023.
- `1023 - knob` goes **down** as the knob goes **up**, so one colour fades out as the other fades in.
- Click **Show data** to watch the knob as a graph, the same trick as the button.

**This is how every colour screen works.** Every dot on a phone, laptop or TV is three tiny lights, red, green and blue, and how much of each it shows makes every colour you see.

---

Done? Go back to the tab with [Week 1's page](../week_1.md).
