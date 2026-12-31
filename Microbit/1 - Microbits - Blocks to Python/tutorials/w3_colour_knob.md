# Week 3 · micro:bits: Blocks to Python
## A knob that mixes colours
**Only if the club's kit has a knob and a colour-changing LED today: ask an assistant or the teacher first.** A real circuit, on a **breadboard** (a board full of holes that holds parts and wires): turn the knob, and a light fades from red, through purple, to blue. You build it in Blocks, then read it in Python. MakeCode: https://makecode.microbit.org/

![Wiring diagram: a micro:bit plugged into a breakout board above a breadboard. A colour-changing (RGB) LED with its four legs in d8 to d11, in the order red, minus (the longest), green, blue. Pin 13 to j8, pin 14 to j10 and pin 15 to j11, each with a resistor jumping the gap to the colour's leg. A short wire from a9 to the bottom minus line, and a long one joining the bottom minus line to the top one. A knob with its three legs in f19, f21 and f23: 3V to j19, pin 1 to j21 (the middle leg), and j23 to the minus line.](../diagrams/colour_knob.png)

**You need:** one of the club's breadboards, with its box of wires; a **knob**; a **colour-changing LED** (a clear light with four legs: it's called an **RGB LED**, three tiny lights in one, **r**ed, **g**reen and **b**lue); and **3 resistors**.

**So far** your micro:bit's pins have been on or off: touched or not, door open or shut. A knob is in between. The micro:bit reads it as a number from **0** (turned all the way down) to **1023** (all the way up).

### Step 1: the knob
<details>
<summary><b>Is your breakout a small green board, plugged into the breadboard itself? Build it this way instead</b> (click to expand)</summary>

The club has two kinds of breadboard. On this one, the micro:bit stands in a small green **breakout** that sits across the gap in the middle of the breadboard. Each of its pins is joined to the line of holes beside its name (**P8** is pin 8): above the breakout, holes **g** to **j**; below it, holes **a** to **d**.

1. Push the breakout into the breadboard across the middle gap, in columns **2** to **12**, with **3V** in column 2 on the **f** side. Push the micro:bit into its slot, lights facing the 3V side.
2. The knob's three legs go in **f22**, **f24** and **f26**.
3. Five wires: **j2** (3V's line) → the **+ line** at the top. **j12** (GND's line) → the **− line** at the top. A short wire from the **+ line** to **j22**. **i4** (pin 1's line) → **i24** (the knob's middle leg). A short wire from **j26** to the **− line**.
4. **Read the names on your breakout:** every wire below starts in the line of holes beside its pin's name. If a name isn't where the picture has it, follow the name, not the hole number.

![Step 1 of 2: a green breakout across the middle gap of a breadboard, in columns 2 to 12. The knob's three legs in f22, f24 and f26. A wire from j2 (3V's line) to the top plus line, one from j12 (GND's line) to the top minus line, a short wire from the plus line to j22, one from i4 (pin 1's line) to i24 (the middle leg), and a short wire from j26 to the minus line.](../diagrams/colour_knob_plug_step1.png)

Then carry on from number 5 below: the code is the same.
</details>

1. Push your micro:bit into the slot on the breadboard's **breakout board**, lights facing you. Every pin has its own metal pin, with its number under it. (GND is called **0V** on this board.)
2. **Find the holes:** every hole has a name, a letter and a number, like **f19**. Each numbered line of five holes (f to j) is joined inside. The long **− line** along the top edge is joined all the way along.
3. The knob's three legs go in **f19**, **f21** and **f23**.
4. Four wires: **0V** → the **− line** at the top. **3V** → **j19**. Pin **1** → **j21** (the knob's middle leg). A short wire from **j23** to the **− line**.

   ![Step 1 of 2: the knob's three legs in f19, f21 and f23. 0V to the minus line at the top, 3V to j19, pin 1 to j21 (the middle leg), and a short wire from j23 to the minus line.](../diagrams/colour_knob_step1.png)

5. **Code it, in Blocks:** in a **New Project**, drag **plot bar graph of** (in **Led**) into **forever**. Into its first hole goes **analog read pin P0** (click **Advanced**, then **Pins**): change it to **P1**. Change **up to** to **1023**.
6. **Predict first:** what will the lights do as you turn the knob?
7. [Download it](#download-it-to-your-microbit) and turn the knob. **Did it work?** The lights fill up as you turn it one way, and empty the other way. Nothing changes? Check pin 1's wire is in line with the knob's **middle** leg.
8. **Flip to Python.** It's one line inside the loop:

```python
def on_forever():
    led.plot_bar_graph(pins.analog_read_pin(AnalogPin.P1), 1023)
basic.forever(on_forever)
```

Read it from the inside out: read pin 1, then plot it.

### Step 2: the colour-changing LED
**How it works:** inside the clear dome are **three tiny lights**: one red, one green, one blue. Each has two ends, like any light: electricity goes in one and out the other. So why four legs, not six?

- **Three legs are the ways in**, one for each colour: **red**, **green** and **blue**. Each goes to its own pin, so your code can turn each colour up and down by itself.
- **The longest leg is the way out**, shared by all three. It goes to **−** (GND). Without it nothing lights: the electricity has nowhere to go.
- **Mixing:** the three lights are so close together that your eyes can't tell them apart, so you see one colour. Red and blue both on looks purple. All three looks white.
- **Why a resistor on each colour's leg?** A pin can push more electricity through a tiny light than it can take. The resistor holds it back. One each, because each light needs its own.

Look closely at the LED when it's off: you can see the three tiny lights, and the metal inside joining them to the legs.

<details>
<summary><b>On the small green breakout? Build the LED this way instead</b> (click to expand)</summary>

1. The LED's four legs go in **g15** to **g18**: red, then **−** (the **longest** leg), then green, then blue. So the longest leg is in **g16**.
2. **A resistor for each colour**, jumping the gap in the middle of the breadboard: **d15** to **f15**, **d17** to **f17**, **d18** to **f18**. (A resistor stops too much electricity going through the light. Either way round works.)
3. Three wires, below the breakout: **c7** (pin 13's line) → **c15**, **b6** (pin 14's line) → **b17**, **a5** (pin 15's line) → **a18**.
4. A wire from **f16**, over the gap, to the bottom **− line**, and a short one from **a12** (GND's line, below the breakout) to the bottom − line.

![Step 2 of 2: the knob and its wires as before, faded. New: the LED's four legs in g15 to g18 (red, minus, green, blue), a resistor from d15 to f15, d17 to f17 and d18 to f18, a wire from c7 (pin 13's line) to c15, one from b6 (pin 14's line) to b17, one from a5 (pin 15's line) to a18, a wire from f16 over the gap to the bottom minus line, and a short wire from a12 (GND's line) to the bottom minus line.](../diagrams/colour_knob_plug_step2.png)

Then carry on from number 5 below: the code is the same.
</details>

1. The LED's four legs go in **d8** to **d11**: red, then **−** (the **longest** leg), then green, then blue. So the longest leg is in **d9**.
2. **A resistor for each colour**, jumping the gap in the middle of the breadboard: **h8** to **e8**, **h10** to **e10**, **h11** to **e11**. (A resistor stops too much electricity going through the light. Either way round works.)
3. Pins **13**, **14** and **15** → **j8**, **j10** and **j11**.
4. A short wire from **a9** to the bottom **− line**, and a long one joining the bottom − line to the top one.

   ![Step 2 of 2: the knob and its wires as before, faded. New: the LED's four legs in d8 to d11 (red, minus, green, blue), a resistor from h8 to e8, h10 to e10 and h11 to e11, pin 13 to j8, pin 14 to j10, pin 15 to j11, a short wire from a9 to the bottom minus line, and a long wire joining the two minus lines.](../diagrams/colour_knob_step2.png)

5. **Code it, in Blocks.** Take **plot bar graph** out of **forever**, and make a variable called **knob**. Into **forever**, in this order:
   - **set knob to** **analog read pin P1**
   - **analog write pin P13 to** knob (in **Pins**: change **P0** to **P13**, and drag your **knob** variable over the number)
   - **analog write pin P15 to** **1023 − knob** (the **0 − 0** block is in **Math**)
6. **Predict first:** when the knob's turned all the way up, which colour? All the way down? In the middle?
7. [Download it](#download-it-to-your-microbit) and turn the knob. **Did it work?** Red fades to purple, then blue.
   - **No light at all?** Is the longest leg in **d9**? Is the long wire joining the two − lines?
   - **The wrong colours?** Your LED's legs may be in a different order: swap the wires in j8, j10 and j11 until red is red.
8. **Flip to Python**, and find your three blocks:

```python
knob = 0

def on_forever():
    global knob
    knob = pins.analog_read_pin(AnalogPin.P1)
    pins.analog_write_pin(AnalogPin.P13, knob)
    pins.analog_write_pin(AnalogPin.P15, 1023 - knob)
basic.forever(on_forever)
```

- `analog_read_pin` reads in between: 0 to 1023. `analog_write_pin` is the same the other way: a light that's partly on.
- `1023 - knob` goes **down** as the knob goes **up**, so blue fades out as red fades in.
- `global knob`: the same line as your hungry pet's `global food`. The loop is changing a variable made outside it.

**This is how every colour screen works.** Every dot on a phone, laptop or TV is three tiny lights, red, green and blue, and how much of each it shows makes every colour you see.

### Change it
- **Type it in Python:** green's on pin **14**. Add a line so green fades in as you turn the knob. What colours can you make now?
- **Your own block:** make a function, `colour`, that sets all three pins at once (Today's Step 5 shows how), so the loop only says what colour it wants.
- **Buttons too:** button A for all red, button B for all blue, and the knob for everything in between.
- **A night light:** the knob sets how bright a white light is (all three colours the same).

### Download it to your micro:bit
Click **Download**. Paired before? It goes straight on. If not, follow MakeCode's steps: [Connecting your micro:bit](../../connecting.md).

**Before you go:** take the parts and wires out, and give them and the breadboard back to an assistant.

---

Done? Go back to the tab with [Week 3's page](../week_3.md) for the next one.
