# micro:bits: Python Inventors
## Week 6: Invent a Gadget
Week 6 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-inv-6](https://mtg101.github.io/CCC/mb-inv-6)** ([TV version](https://mtg101.github.io/CCC/mb-inv-6/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

Today there are no steps to follow. You and your partner invent a gadget of your own, from the parts you've used this course, and leave it running for your family at pickup.

### 1. Pick an idea (5 minutes)
Use one of these, or make up your own:
- **A theremin:** a musical instrument you play without touching it. The closer your hand, the higher the note. (Distance sensor.)
- **A mood lamp:** turn the knob to pick the light strip's colour, and the button switches between patterns. (Knob, button, strip.)
- **A parking sensor with a screen:** the distance in big numbers on the screen, and the strip as a bar that fills up as you get closer. (Distance sensor, screen, strip.)
- **A safe:** turn the knob to each number of the combination, shown on the screen, and press the button after each one. Get it right and the RGB LED goes green. (Knob, button, screen, RGB LED.)
- **A quiz machine:** questions on the screen, answers on A and B, and the strip shows your score. (Screen, strip.)
- **A room monitor:** temperature and light level on the screen, and the RGB LED goes red when it's too hot. (Screen, RGB LED.)
- **A Game of Life machine:** start from Week 4's big challenge. The knob sets how full the screen starts, the button starts again, and the micro:bit beeps when everything has died. (Screen, knob, button.)
- **A radio doorbell** (with another pair): the distance sensor sees someone at the door, and the other micro:bit plays a tune and shows it on its screen.

### 2. Plan it, on paper (10 minutes)
Before you touch a wire, write down together:
1. **What it does**, in one sentence.
2. **Which parts**, and **which pins** (see the table below: two parts can't use the same pin).
3. **How you'll test it**: "when I turn the knob all the way, the strip goes all blue".

Show your plan to a helper.

### 3. Build it one part at a time
Don't build everything and then hope! Add **one part**, write the code just for that part, and test it. When it works, add the next. One of you builds, the other types, then swap for the next part.

**Make each part its own function**, like `lights()` in Week 1 and `average_distance()` in Week 3. Then the main code reads like your plan.

### The parts, and their pins
| Part | Pins | Wiring diagram | Extension |
|---|---|---|---|
| LEDs (traffic lights) | 0, 1, 2 | [Week 1](diagrams/traffic_lights.png) | none |
| Button | 8 | [Week 1](diagrams/crossing.png) | none |
| Knob | 1 | [Week 2](diagrams/knob.png) | none |
| RGB LED | 13, 14, 15 | [Week 2](diagrams/rgb_knob.png) | none |
| Distance sensor | 1 (TRIG) and 2 (ECHO) | [Week 3](diagrams/distance.png) | **sonar** |
| Screen | 19 and 20 | [Week 4](diagrams/oled.png) | **SSD1306_OLED** |
| Light strip | 0 | [Week 5](diagrams/strip_distance.png) | **neopixel** |

**Two parts on the same pin?** Move one:
- The **knob** has to stay on pin **0, 1 or 2**: only those can read a number from 0 to 1023.
- The **distance sensor** can move to pins **12** and **16**: wire it there, and change the code to `sonar.ping(DigitalPin.P12, DigitalPin.P16, PingUnit.CENTIMETERS)`.
- The **LEDs** can go on any free pin: change the pin numbers in your code to match.
- **Power:** lots of parts need 3V and 0V. Join 3V to the **+ line** and 0V to the **− line** once, then take power from the lines (like Week 5).

### 4. Make it better
When it works:
- **Show its mode:** a startup picture, or a "ready" light.
- **Make it easy for someone else to use:** would your family know what to do without you telling them? Add words on the screen, or a picture on the micro:bit.
- **Tidy the code:** are there bits you've copied and pasted? Make them a function.

### At pickup
Leave your gadget running, and show your family what it does, and how you made it. Then everything goes back in the kit box (count the LEDs!).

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

[← Week 5](week_5.md) · [All weeks](students.md)
