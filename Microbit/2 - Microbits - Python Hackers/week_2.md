# micro:bits: Python Hackers
## Week 2: A Screen of Your Own
Week 2 of 6. The micro:bit Python editor (where we write the code): https://python.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-hack-2](https://mtg101.github.io/CCC/mb-hack-2)** ([TV version](https://mtg101.github.io/CCC/mb-hack-2/tv))

How every class works, and Python and breadboard tips: [the course page](README.md#for-students-how-every-class-works).

**Asking for help?** Say what you're trying to do and what happens instead, like "the micro:bit shows the tick, but the screen stays blank", not just "it's broken".

The micro:bit's screen is 25 lights. Today you add a real screen, 128 dots across and 64 down, and a **game controller** built out of buttons: then you draw, and make games.

**Coming up, at the end:** this week's big project, a game controller you build out of buttons, and an Etch-a-Sketch to draw with it. First, a warm up, to get you there.

### Start here: say hello

**You need:** the [little screen](BOM.md#4-the-screen) (with [pins fitted](BOM.md#4-the-screen) on 19 and 20), and 4 [jumper wires](BOM.md#1-the-board-and-wires). Each part links to where to buy one, to build it at home.
An assistant has already fitted pins 19 and 20 on your breakout: the screen needs those two.

![Wiring diagram: the micro:bit in the Kitronik breakout. 0V to j24 (the screen's GND), 3V to j25 (VCC), pin 19 to j26 (SCL) and pin 20 to j27 (SDA). The screen's pins are in f24 to f27, with the screen lying over the bottom half of the breadboard.](diagrams/oled.png)

1. **Build:** take everything else off the breadboard. **Read the labels on your screen's pins first:** the order here is GND, VCC, SCL, SDA. If yours is different, ask an assistant: GND and VCC the wrong way round can break the screen.
2. Push the screen's pins into **f24** to **f27**. **0V** → **j24** (GND), **3V** → **j25** (VCC), pin **19** → **j26** (SCL), pin **20** → **j27** (SDA).
3. **Get the starter:** download **[the Python Hackers starter](drivers/hackers.hex)** (a file called `hackers.hex`). In the editor, go to its **Home** page (click **Home** at the top), click **Import** and pick `hackers.hex` (it's in **Downloads**). It opens as a project called **hackers**, with three **drivers** in it: click **Files** on the left to see them.

   ![python.microbit.org's Home page: My projects, with the Import button next to it.](images/week_2/import.png)

   A driver is code that knows how to talk to a part, so your program doesn't have to. Last week's lights and buttons didn't need one (on or off, through a pin), but the screen does. You've used one before, if you did Blocks to Python: the light strip's, `import neopixel`, which comes built into MicroPython. Ours don't, so they come in the starter: `oled` for the screen, `robot` for the robot (next week) and `ir` for infrared (Week 5). **Open the starter at the start of every class from now on.**
4. **Code:** replace what's in `main.py` with:

```python
from microbit import *
import oled

oled.text("Hello!", 0, 0)
oled.show()
```

5. [Send it](#send-it-to-your-microbit). Hello! **The simulator can't show the screen:** it prints what would be on it instead (click **Show serial** under the simulator), so you can check your code there first.

- `import oled` brings in the screen's driver. `oled.text("Hello!", 0, 0)` writes at **0** across and **0** down: the top left corner. `oled.show()` puts it on the screen: nothing appears until you show it.
- **A screen shows whatever its code says.** You made yours say Hello!. Somebody else's code can make a screen say anything: "You've won a prize!", or "Your computer has a virus: ring this number now". A pop-up like that is just somebody's code, usually a crook's. Don't ring, don't click: close it, and tell a grown-up.
- **Nothing on the screen?** Circuit or code? Leave the cable in and click **Show serial**. **No screen found** means the micro:bit can't hear the screen: check its four wires against its labels. Not that? Look for a red line in your code.

### Today
Each one opens in a new tab. Go in order: each one builds on the last.

**Warm up:**
1. **[Words and numbers](tutorials/w2_words_and_numbers.md):** a dashboard of the micro:bit's own sensors, on your screen.
   - **Talk about:** what's a driver, and where do they come from? (The picture on the page shows three ways.)

**This week's big project: a game controller, and an Etch-a-Sketch**

Every games controller is just buttons, each wired to its own pin. Build one with four, like arrow keys, then use it to draw on your screen, like an Etch-a-Sketch: a hugely popular drawing toy from long before phones, where two knobs draw one long line, and you shake it to wipe it clean.

![The Etch-a-Sketch on the screen: a line the pen has drawn as the buttons moved it, and the pen at its end.](ideas/screen_etch.png)

2. **[Build a game controller](tutorials/w2_controller.md):** four buttons, step by step, and a test that checks every one.
3. **[An Etch-a-Sketch](tutorials/w2_etch_a_sketch.md):** the buttons draw on the screen. Shake to erase, like the real one, then tilt to draw.
   - **Talk about:** on the screen, **y** goes **down**, not up like in maths. Why might screens count from the top?

### More
- **[Change it, and challenges: more on the screen](tutorials/w2_challenges.md):** draw a picture, a menu, catch, a maze, snake, a spirit level, a clock, and more.
- **[Big challenge: the Game of Life](tutorials/w2_game_of_life.md):** shapes that wobble, crawl and grow, from four simple rules.

### Send it to your micro:bit
Try your code in the simulator first (on the right of the editor): it runs your program, and anything it `print`s shows under it (click **Show serial**). It can't light your LEDs or read your parts: it prints what would be on the screen instead. Then plug the USB cable into the micro:bit, in its slot on the breakout, and click **Send to micro:bit**.
- **The first time** (and whenever you swap laptop or micro:bit), follow the steps and pick your micro:bit from the list (like [connecting in MakeCode](../connecting.md)). It's slow the first time, because it puts MicroPython onto your micro:bit.
- **After that,** it goes straight on, and your circuit comes to life. Changed your code? Send it again.
- **Send to micro:bit doesn't work?** Click **Save** instead, and drag the file it downloads onto the **MICROBIT** drive.
### Before you go
- Unplug the USB cable, then put every part back in the kit box (count the buttons!), so it's all there next week.
- **Show your family** at pickup: tell them what you built.
- **Carry on at home: take your code home as a QR code.** In the editor, click in your code and press **Ctrl+A**, then **Ctrl+C**. Open **[mtg101.github.io/CCC/code](https://mtg101.github.io/CCC/code)**, paste it in (**Ctrl+V**), click **Make the QR code**, and scan it with a phone (your family's, at pickup). Your code is inside the link: nothing is uploaded. At home, the page tells you to start from [the starter](drivers/hackers.hex), for the drivers. [Step by step](../saving.md#the-microbit-python-editor-pythonmicrobitorg-take-your-code-home).

### For families
- **What we did:** Your child wired up a little screen and wrote on it, then built a game controller from buttons and coded an Etch-a-Sketch for it.
- **At home:** Open the link from the QR code your child made at pickup (send it from the phone to a computer): it shows the program, and how to put it into [python.microbit.org](https://python.microbit.org/), where it runs in the simulator, no micro:bit needed. The screen's code needs our drivers: the page says to start from [the starter](drivers/hackers.hex).
- **Want to buy the kit to try at home?**
  - **A micro:bit:** the **micro:bit V2 Go** kit (the micro:bit, a USB cable and a battery pack), about £18 plus postage, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack).
  - **The screen:** [section 4](BOM.md#4-the-screen) of our shopping list. Its pins need fitting: we use hammer headers, no soldering.

---

[← Week 1](week_1.md) · [All weeks](README.md#the-six-weeks) · [Week 3 →](week_3.md)
