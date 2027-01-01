# micro:bits: micro:bit to Pico
## Week 1: Lights, Buttons and Knobs
Week 1 of 6. The micro:bit Python editor (where we write the code): https://python.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-pico-1](https://mtg101.github.io/CCC/mb-pico-1)** ([TV version](https://mtg101.github.io/CCC/mb-pico-1/tv))

How every class works, and Python and breadboard tips: [the course page](README.md#for-students-how-weeks-1-and-2-work).

**Asking for help?** Say what you're trying to do and what happens instead, like "the red light comes on, but the green one never does", not just "it's broken".

You work in pairs: one of you builds the circuit, the other types the Python, then you swap for the next step.

In Blocks to Python you clipped sensors and a light strip onto the micro:bit's **pins**. Now you build your own circuits for them, on a **breadboard**: for **prototyping**, trying an idea out quickly. Nothing is glued or soldered, so you can pull it apart and try again. Your code switches a pin **on** (1) or **off** (0), and whatever is wired to it switches with it. Lights, buzzers, motors, robots: they all work like this.

**Coming up, at the end:** this week's big project, a pedestrian crossing: traffic lights that stop for you when you press a button. First, a warm up, to get you there.

### Your kit
- **The breakout board.** The micro:bit plugs into its slot, and every pin comes out on a metal pin, labelled with its number. GND is called **0V** on ours.
- **The breadboard.** Metal strips inside join the holes: every **numbered line of five** (f to j at the top, a to e at the bottom), and the long **+** and **−** lines along the edges, all the way along. Every hole has a name, like **h3**.
- **Jumper wires** join the breakout's pins to the breadboard: the socket end pushes onto a pin, and the pin end into a hole.

![Inside a breadboard: each numbered line of five holes is joined, the gap splits the two halves, and the + and − lines along the edges are joined all the way along.](diagrams/breadboard_inside.png)

**A circuit is a loop:** out of a pin, through your parts, and back to **0V**. A gap anywhere, and nothing works.

**LEDs only work one way round:** the **long leg** towards the pin, the **short leg** (on the flat side) towards **0V**. Not lighting? Flip it first! The **resistor** stops too much electricity going through it, either way round.

### Start here: blink an LED, in Python

**You need:** the [breadboard and breakout](BOM.md#1-the-board-and-wires) with your micro:bit, a [red LED and a resistor](BOM.md#2-lights-and-resistors), and 2 [jumper wires](BOM.md#1-the-board-and-wires). Each part links to where to buy one, to build it at home.

![Wiring diagram: the micro:bit plugged into the Kitronik breakout. A jumper wire from pin 0 to j3, next to the red LED's long leg in h3, and one from 0V to the minus line. A resistor goes from i4 up to the minus line.](diagrams/one_led.png)

1. **Build:** the red LED's long leg in **h3**, short leg in **h4**. A resistor from **i4** up to the **− line**. Jumper wires: pin **0** → **j3**, and **0V** → the **− line**.
2. **Code:** open https://python.microbit.org/, the real MicroPython you met at the end of Blocks to Python. On its **Home** page, click **New project**, then **Create** (and **Start coding**, the first time). Delete the example code, and type:

```python
from microbit import *

while True:
    pin0.write_digital(1)
    sleep(500)
    pin0.write_digital(0)
    sleep(500)
```

3. Send it to your micro:bit (steps at the [bottom of the page](#send-it-to-your-microbit)). Your LED blinks! (The simulator has no LED on pin 0, so there's nothing to see there this time.)

`pin0.write_digital(1)` switches pin 0 on, and `0` switches it off. Every pin has a name like that: `pin1`, `pin2`, up to `pin20`.

### Today
Each one opens in a new tab. Go in order: each one builds on the last.

**Warm up:**
1. **[A knob that mixes colours](tutorials/w1_knob.md):** turn it, and an RGB LED fades from red to blue. Pins that go **in between** on and off, and your own command, a **function**.
   - **Talk about:** every dot on a phone, laptop or TV is three tiny lights like this one. What colour do red and green make together? Guess, then try it.
2. **[Traffic lights, with a function](tutorials/w1_traffic_lights.md):** red, red and amber, green, amber: one function, four lines.
   - **Talk about:** the amber has to last longer. How many lines do you change? And without the function?

**This week's big project: a pedestrian crossing**

Your traffic lights, plus a button: press it, the lights go red, and the green man beeps. Then, when something doesn't work, find out whether the bug's in the circuit or the code: the trick you'll use every week.

![Wiring diagram: the three traffic light LEDs as before, plus a button across the middle gap in e20, f20, e22 and f22. A jumper wire from pin 8 to j20, a short wire from j22 to the minus line, and 0V to the minus line.](diagrams/crossing.png)

3. **[A crossing button](tutorials/w1_crossing.md):** press it, and the green man beeps.
   - **Talk about:** pressed reads **0**, not 1. So in the simulator, where every pin reads 0, what does your crossing think is happening?
4. **[Circuit or code?](tutorials/w1_circuit_or_code.md)** Find where a bug is, before you change anything.
   - **Talk about:** don't guess, test one thing at a time. Why might guessing make it worse?

### More
- **[Change it, and challenges: more lights](tutorials/w1_challenges.md):** SOS in Morse, a mood light, a breathing light, find the secret colour, count in binary, 30 lights on one pin (a light strip), and more.

### Send it to your micro:bit
Try your code in the simulator first (on the right of the editor): it runs your program, and anything it `print`s shows under it (click **Show serial**). It can't light your LEDs or read your parts. Then plug the USB cable into the micro:bit, in its slot on the breakout, and click **Send to micro:bit**.
- **The first time** (and whenever you swap laptop or micro:bit), follow the steps and pick your micro:bit from the list (like [connecting in MakeCode](../connecting.md)). It's slow the first time, because it puts MicroPython onto your micro:bit.
- **After that,** it goes straight on, and your circuit comes to life. Changed your code? Send it again.
- **Send to micro:bit doesn't work?** Click **Save** instead, and drag the file it downloads onto the **MICROBIT** drive.

### Before you go
- Unplug the USB cable, then put every part back in the kit box (count the LEDs!), so it's all there next week.
- **Show your family** at pickup: tell them what you built, and how a pin switches a light.
- **Carry on at home: take your code home as a QR code.** In the editor, click in your code and press **Ctrl+A**, then **Ctrl+C**. Open **[mtg101.github.io/CCC/code](https://mtg101.github.io/CCC/code)**, paste it in (**Ctrl+V**), click **Make the QR code**, and scan it with a phone (your family's, at pickup). Your code is inside the link: nothing is uploaded. [Step by step](../saving.md#the-microbit-python-editor-pythonmicrobitorg-take-your-code-home).

### For families
- **What we did:** Your child built real circuits on a breadboard, the way engineers try out an idea: lights, buttons and a knob, each switched or read by a pin of the micro:bit, in Python.
- **At home:** Open the link from the QR code your child made at pickup (send it from the phone to a computer): it shows the program, and how to put it into [python.microbit.org](https://python.microbit.org/), where it runs in the simulator, no micro:bit needed.
- **Want to buy the kit to try at home?**
  - **A micro:bit:** the **micro:bit V2 Go** kit (the micro:bit, a USB cable and a battery pack), about £18 plus postage, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack).
  - **The breadboard and parts:** [the board and wires](BOM.md#1-the-board-and-wires), [lights](BOM.md#2-lights-and-resistors) and [buttons and a knob](BOM.md#3-buttons-and-a-knob) on our shopping list.

---

[All weeks](README.md#the-six-weeks) · [Week 2 →](week_2.md)
