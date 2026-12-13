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
- **A weather station:** temperature and light on the screen, with the highest and lowest since it was switched on, and the RGB LED showing hot or cold. (Screen, RGB LED.)
- **A fridge door alarm:** the light sensor sees the door open (it's light inside a fridge!), and after 10 seconds it beeps and flashes red. (RGB LED or strip.)
- **A box guard:** the distance sensor watches your pencil case, and a radio message tells your partner's micro:bit if a hand comes near. (Distance sensor.)
- **A music box:** the knob picks a tune, the button plays it, and the strip dances in time. (Knob, button, strip.)
- **A pet on the screen:** draw a face that gets hungry over time; the button feeds it, and the knob plays with it. (Screen, knob, button.)
- **A scoreboard** for a table game: two buttons, one for each team (not a race: one point each time someone scores), and the scores big on the screen. (Two buttons, screen.)

### 2. Plan it, on paper (10 minutes)
Before you touch a wire, write down together:
1. **What it does**, in one sentence.
2. **Which parts**, and **which pins** (see the table below: two parts can't use the same pin).
3. **How you'll test it**, as a test table like Week 5's: "turn the knob all the way → the strip goes all blue". One row for each thing it should do.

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

### When it doesn't work
It won't, at first: that's normal, even for professionals. Don't guess. Use what you've learned:
- **Circuit or code?** (Week 1.) Does the part work with a tiny program that only tests that part? Then it's your code.
- **Make it tell you.** `serial.write_value` and **Show data** (Weeks 1 to 3), or show a number or the mode on the micro:bit's screen (Week 5).
- **Go back a step.** It worked before you added the last part? The bug is in the last part. That's why you build one part at a time.
- **Explain it to your partner,** line by line. Halfway through, you'll often spot it yourselves.

### 4. Make it better
When it works:
- **Show its mode:** a startup picture, or a "ready" light.
- **Make it easy for someone else to use:** would your family know what to do without you telling them? Add words on the screen, or a picture on the micro:bit.
- **Tidy the code:** are there bits you've copied and pasted? Make them a function. Do your names say what things are (`distance`, not `d`)?
- **Run your test table again,** every row, after every change.

### Finished early?
- **Add a part:** what would make it better? A sound, a screen, a light? Plan it, then add it the same way: one part, tested.
- **A second mode:** a button that switches your gadget between two ways of working, like Week 5's modes.
- **A user guide:** write three lines on paper, or on the screen at startup, so someone who's never seen it knows what to do. Then give it to another pair to try without your help. Did they manage?
- **Swap and test:** test another pair's gadget against **their** test table. Find a bug? Tell them nicely: that's what testers do!

### You worked like real engineers
Look at what you did today: an idea, a plan on paper, a list of tests, then building **one part at a time**, testing each, finding bugs and fixing them, in pairs. That's how real products are made, from phones to washing machines to space probes. The only difference is the size.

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
