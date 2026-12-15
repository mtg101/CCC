# micro:bits: Python Hackers
## Week 2: A Screen of Your Own
Week 2 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-hack-2](https://mtg101.github.io/CCC/mb-hack-2)** ([TV version](https://mtg101.github.io/CCC/mb-hack-2/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

**Asking for help?** Say what you're trying to do and what happens instead, like "the micro:bit shows the tick, but the screen stays blank", not just "it's broken".

The micro:bit's screen is 25 lights. Today you add a real screen, 128 dots across and 64 down, a **distance sensor** that measures with sound, and a **game controller** built out of buttons: then you draw, and make games.

### Start here: say hello
An assistant has already fitted pins 19 and 20 on your breakout: the screen needs those two.

![Wiring diagram: the micro:bit in the Kitronik breakout. 0V to j24 (the screen's GND), 3V to j25 (VCC), pin 19 to j26 (SCL) and pin 20 to j27 (SDA). The screen's pins are in f24 to f27, with the screen lying over the bottom half of the breadboard.](diagrams/oled.png)

1. **Build:** take everything else off the breadboard. **Read the labels on your screen's pins first:** the order here is GND, VCC, SCL, SDA. If yours is different, ask an assistant: GND and VCC the wrong way round can break the screen.
2. Push the screen's pins into **f24** to **f27**. **0V** → **j24** (GND), **3V** → **j25** (VCC), pin **19** → **j26** (SCL), pin **20** → **j27** (SDA).
3. **Code:** click **Extensions**, search **oled**, and add **SSD1306_OLED**. Then:

```python
OLED.init(128, 64)
OLED.write_string_new_line("Hello!")
```

4. [Download it](#download-it-to-your-microbit). **The simulator won't show the screen,** so download after every change today.

**Nothing on the screen?** Circuit or code? Add `basic.show_icon(IconNames.YES)` after `OLED.init`: if the tick shows but the screen stays dark, your code is running, so check the screen's four wires against its labels. No tick? The code stopped: look for a red line.

### Today
Each one opens in a new tab.
1. **[Words and numbers](tutorials/w2_words_and_numbers.md):** a dashboard of the micro:bit's own sensors, on your screen.
2. **[How far away?](tutorials/w2_distance.md)** A distance sensor that measures with an echo, and a parking sensor that beeps.
3. **[Build a game controller](tutorials/w2_controller.md):** four buttons, like arrow keys, step by step.
4. **[An Etch-a-Sketch](tutorials/w2_etch_a_sketch.md):** the buttons draw on the screen. Then tilt to draw.

### More
- **[Change it, and challenges: more on the screen](tutorials/w2_challenges.md):** draw a picture, a menu, catch, a maze, snake, a spirit level, a clock, and more.
- **[Big challenge: the Game of Life](tutorials/w2_game_of_life.md):** shapes that wobble, crawl and grow, from four simple rules.

### Download it to your micro:bit
**The simulator can't show the screen or the sensors,** so download after every change today. Then plug the USB cable into the micro:bit, in its slot on the breakout, and click **Download**.
- **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps, click your micro:bit in the list, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
- **After that,** **Download** puts it straight on, and your circuit comes to life. Changed your code? Download it again.

### Before you go
- Unplug the USB cable, then put every part back in the kit box (count the buttons!), so it's all there next week.
- **Show your family** at pickup: tell them what you built, and open your **Share** link at home to show them your code.
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, or copy the **link** onto paper. It opens in MakeCode at home, no account needed. More: [Keeping your projects](../saving.md).

---

[← Week 1](week_1.md) · [All weeks](students.md) · [Week 3 →](week_3.md)
