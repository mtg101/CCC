# micro:bit Inventors
## Week 3: Dimmers and Knobs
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

### Change it
- Make the knob set how fast the LED **blinks** instead.
- Show the knob's number on the screen when you press **A**.
- Turn it the other way round: knob up, LED dimmer (hint: **1023 −** the reading).

### Challenge
- A **theremin**: **play tone** with the knob's reading as the frequency. Turn to change the note!
- A **safe**: the knob has to be in the right place, then you press **A**. Right number? Show a tick. Wrong? A cross and a buzz.
- Put your traffic lights back, and make the knob choose which light is on.

### Download it to your micro:bit
Try your code in the simulator first, then:
1. Plug the USB cable into the micro:bit, in its slot on the breakout board.
2. The first time, click the **...** next to **Download**, choose **Connect device**, and pick your micro:bit. After that, just click **Download**.
3. Watch the light on the back flash. Now your code is running on the real micro:bit, and your circuit!
4. Changed your code? Download it again.

---

[← Week 2](week_2.md) · [All weeks](students.md) · [Week 4 →](week_4.md)
