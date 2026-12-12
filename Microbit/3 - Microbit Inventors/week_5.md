# micro:bit Inventors
## Week 5: Words on a Screen
Week 5 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb3-5](https://mtg101.github.io/CCC/mb3-5)** ([TV version](https://mtg101.github.io/CCC/mb3-5/tv))

How every class works, breadboard tips, and how to ask for help: [the course page](students.md).

The micro:bit's screen is 25 lights. Today you add a real screen: 128 dots across and 64 down, with room for words, numbers and drawings.

### Quick win: say hello
A helper has already fitted pins 19 and 20 on your breakout: the screen needs those two.

![Wiring diagram: the micro:bit in the Kitronik breakout. 0V to j24 (the screen's GND), 3V to j25 (VCC), pin 19 to j26 (SCL) and pin 20 to j27 (SDA). The screen's pins are in f24 to f27, with the screen lying over the bottom half of the breadboard.](diagrams/oled.png)

1. **Read the labels on your screen's pins first.** The order here is GND, VCC, SCL, SDA. If yours is different, ask a helper: wiring GND and VCC the wrong way round can break the screen.
2. Push the screen's pins into **f24** to **f27**, with the screen lying over the bottom half of the breadboard.
3. Jumper wires: **0V** → **j24** (GND), **3V** → **j25** (VCC), pin **19** → **j26** (SCL), pin **20** → **j27** (SDA).
4. In MakeCode, click **Extensions**, search **oled**, and add **SSD1306_OLED**.
5. Build:
   - **on start** → **initialize OLED with width 128 height 64** → **show string "Hello!"**
6. Download it. Words on your screen!

**The simulator won't show the screen:** you'll only see it on the real one. So download after every change.

### Main build: a sensor display
Put the knob back from Week 3, on pin 1. Show its reading on the screen, with a label:
- **forever** → **clear OLED display** → **show string "Knob:"** → **show number (analog read pin P1)** → **pause 500 ms**

Turn the knob: the number on the screen changes.

### Change it
- Show your name, and a message when you press **A**.
- Show a score that goes up every time you press your own button (from Week 1).
- Draw shapes: look for **draw rectangle**, **draw circle** and **draw line** in the OLED blocks. The screen is 128 dots across (x 0 to 127) and 64 down (y 0 to 63).

### Challenge
- A **bar chart**: draw a rectangle whose width is the knob's reading divided by 8.
- A **tape measure**: put the distance sensor back from Week 4, and show the distance on the screen in cm, with a message when something's too close.
- A **chat screen**: show radio messages from another table on your screen.

### Download it to your micro:bit
Try your code in the simulator first, then:
1. Plug the USB cable into the micro:bit, in its slot on the breakout board.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is running on the real micro:bit, and your circuit!
4. Changed your code? Download it again.

---

[← Week 4](week_4.md) · [All weeks](students.md) · [Week 6 →](week_6.md)
