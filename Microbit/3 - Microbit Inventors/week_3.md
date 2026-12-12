# micro:bit Inventors
## Week 3: Dimmers, Knobs and Colours
Week 3 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb3-3](https://mtg101.github.io/CCC/mb3-3)** ([TV version](https://mtg101.github.io/CCC/mb3-3/tv))

How every class works, breadboard tips, and how to ask for help: [the course page](students.md).

So far your pins have been **on** or **off**. Today they go in between: dim, bright, and everything in the middle.

### Quick win: fade an LED
Just the red LED from Week 1: take the rest out, or leave them in.

![Wiring diagram: the micro:bit plugged into the Kitronik breakout. A jumper wire from pin 0 to j3, next to the red LED's long leg in h3, and one from 0V to the minus line. A resistor goes from i4 up to the minus line.](diagrams/one_led.png)

**digital write** is on or off. **analog write** can be anything from **0** (off) to **1023** (full brightness). Build:
- **forever** → **for index from 0 to 100** (under **Loops**) → **analog write pin P0 to (index × 10)** → **pause 10 ms**

Download it. The LED fades up, then snaps off and starts again.

**Change it:** make it fade faster. Then add a second loop that fades it back **down**, so it breathes in and out.

### Main build: a knob
A **potentiometer** is a knob that turns. Its middle leg gives a number that changes as you turn it.

![Wiring diagram: the red LED on pin 0 as before. A knob (potentiometer) with its three legs in f19, f21 and f23. 3V to j19, pin 1 to j21 (the middle leg), and a short wire from j23 to the minus line.](diagrams/knob.png)

1. Push the knob's three legs into **f19**, **f21** and **f23**. (Yours might have legs closer together: ask a helper.)
2. Jumper wires: **3V** → **j19**, pin **1** → **j21** (the middle leg), and a short one from **j23** to the **− line**.
3. Build:
   - **forever** → **plot bar graph of (analog read pin P1) up to 1023**
4. In the simulator, drag pin 1 to try it. Then download, and turn your knob: the bar graph goes up and down!

**analog read** gives a number from **0** to **1023**, depending on where the knob is.

### Then: a dimmer switch
Add **analog write pin P0 to (analog read pin P1)** inside your **forever**. Now the knob sets the LED's brightness, like a real dimmer switch.

### Then: mix any colour
Last week you had three LEDs, one colour each. An **RGB LED** has three tiny LEDs inside one bulb: **r**ed, **g**reen and **b**lue. Turn on more than one and they mix.

1. Take out the red LED, its resistor and the pin 0 wire. Leave the knob where it is.
2. Wire up the RGB LED. Its **longest leg is −**. Each colour leg gets its own resistor, which jumps the gap in the middle of the breadboard.

![Wiring diagram: an RGB LED with its four legs in d8 to d11, in the order red, minus (the longest), green, blue. Pin 13 to j8, pin 14 to j10 and pin 15 to j11, each with a resistor jumping the gap to the colour's leg. A short wire from a9 to the bottom minus line, and a long one joining the bottom minus line to the top one. The knob is still on pin 1.](diagrams/rgb_knob.png)

3. Build: **on button A pressed** → **digital write pin P13 to 1**. Download it and press **A**: red!
4. Now try pin 14 (green) and pin 15 (blue). Then turn on two at once, then all three:

| Turn on | You get |
|---|---|
| red + green | yellow |
| red + blue | purple |
| green + blue | sky blue (cyan) |
| red + green + blue | white! |

5. Now use **analog write** for each colour, so you choose *how much* of each: **analog write P13 to 1023**, **P14 to 200**, **P15 to 0**. What colour is that? Try your own numbers.

**This is how every colour screen works.** Your phone, a laptop, the TV on the wall: every dot on the screen is three tiny lights, red, green and blue, side by side. Each dot sets how much of each it shows, and that's how they make every colour you've ever seen on a screen. If a helper has a magnifying glass, look at the TV through it: you'll see the tiny red, green and blue lights.

Remember the light strip from the Blocks course? Every light on it is an RGB LED with a little chip inside, so it needs one wire instead of three.

### Change it
- Make the knob set how fast the LED **blinks** instead.
- Show the knob's number on the screen when you press **A**.
- Turn it the other way round: knob up, LED dimmer (hint: **1023 −** the reading).
- Find your favourite colour. Write down its three numbers.

### Challenge
- A **theremin**: **play tone** with the knob's reading as the frequency. Turn to change the note!
- A **safe**: the knob has to be in the right place, then you press **A**. Right number? Show a tick. Wrong? A cross and a buzz.
- A **colour knob**: in a **forever**, analog write the knob's reading to red and **1023 −** the reading to blue. Turn it: red fades to purple, then blue.
- A **mood light**: press **A** to pick a new random colour (**pick random 0 to 1023** for each of the three).
- Put your traffic lights back, and make the knob choose which light is on.

### Download it to your micro:bit
Try your code in the simulator first, then:
1. Plug the USB cable into the micro:bit, in its slot on the breakout board.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is running on the real micro:bit, and your circuit!
4. Changed your code? Download it again.

---

[← Week 2](week_2.md) · [All weeks](students.md) · [Week 4 →](week_4.md)
