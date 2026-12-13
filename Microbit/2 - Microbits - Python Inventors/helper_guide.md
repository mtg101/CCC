# micro:bits: Python Inventors: Helper's Guide
For the teacher and helpers: how each class runs, helping with circuits and Python, and notes week by week. Back to the [course summary](README.md) · The [student page](students.md)

## Why it's built like this
Blocks to Python already did radio and MicroPython, so this course doesn't repeat them. Each week adds one new part and one new Python idea, and the class moves fast (students raced through the tutorials in the one-off micro:bit class we ran in December 2026). The last two weeks pull it together: Week 5 combines two parts into something real, and Week 6 is the students' own design.

Every page has the full wiring diagram for its own circuits.

## Which Python
- **MakeCode Python, all six weeks.** It has a simulator, and its extensions (**sonar** for the distance sensor, **SSD1306_OLED** for the screen, **neopixel** for the strip) work in Python. Anyone stuck can flip to **Blocks** to see their code as blocks.
- Students met MicroPython at the end of Blocks to Python. It can drive all these parts too, but the screen and distance sensor need extra files or fiddly timing code, so it's a challenge for home, not a class.
- **If MakeCode writes a name a bit differently from the handout, trust MakeCode.** It updates its Python now and then. Typing a dot after `pins`, `OLED` or `strip` shows the choices.

## How every class works
Built on [the Scratch 2026-11 learnings](../../Scratch%202026-11/learnings.md):

| Time | What | Notes |
|---|---|---|
| As each pair arrives | **Welcome + quick win** | "Grab your kit box and a micro:bit, open this week's page (short link on the TV), and build the quick win." 30 seconds, no big intro. |
| First 10–15 minutes | **Everyone gets a win** | The quick win is a small circuit and a few lines of Python. Helpers go round checking wiring hole by hole. |
| Most of the hour | **Main build, change it, challenges** | Pairs work down the page. When something works, ask a "change it" question before they move on. |
| Last 5 minutes | **Pack up, show your family** | Every part back in the box (count the LEDs!). Encourage students to show their family at pickup. No show and tell to the class. |

**In pairs:** one builds, one types, then swap each step. Watch for one person doing everything.

**Fast feedback:** MakeCode's simulator shows the pins switching on and off, so the code can be checked before the circuit's finished. (It can't show the distance sensor or the screen: those weeks, download often.)

## Helping with circuits
Most problems are one of these, roughly in this order:
1. **The LED's the wrong way round.** Long leg towards the pin. Flip it first.
2. **One hole out.** Check each leg and wire against the diagram, hole by hole.
3. **The micro:bit isn't pushed all the way into the breakout.**
4. **No 0V wire** to the − line, so there's no loop.
5. **A part in the same line of five as both its legs** (an LED or resistor across a single line does nothing).
6. **Code on the wrong pin** (`P1` in the code, pin 2 on the board).

**Safety:** unplug the USB cable before changing wires. Never wire 3V straight to 0V. Nothing here gets hot or uses more than 3 V, but a short circuit can make the micro:bit restart.

Let them drive: point at the hole, don't move the wire for them.

## Helping with Python
Most problems are spaces at the start of a line (indentation), a missing `:` or `)`, or a capital letter in the wrong place. MakeCode underlines the line in red: hover over it.

## Week by week, for helpers
- **Week 1:** the breadboard is new, so as each pair arrives, show them the "Your kit" section and how the holes join inside. One builds, one types, then swap. `def lights(red, amber, green, wait)` is the big idea: one function, four calls.
- **Week 2:** the RGB LED's longest leg is −. The colour knob is maths: `1023 - knob` makes one colour go down as the other goes up.
- **Week 3:** the **sonar** extension has to be added in every new project (Extensions, search **sonar**). The simulator can't show a distance: download often. The average is the idea to talk about: why do the readings jump about, and why does adding five and dividing by five help?
- **Week 4:** the screen needs the **SSD1306_OLED** extension, and hammer headers on pins 19 and 20 (fitted before the course: see [KIT.md](KIT.md)). No simulator for the screen, so download after every change. `"Knob: " + str(knob)` is the idea: text and numbers have to be joined on purpose. For the fastest pairs there's a big challenge, **Conway's Game of Life** on the screen (one of the club's students loves it). It's a long program to type, so it's only for pairs who have finished everything else. The idea to talk about is "complex things from simple rules": three rules, and shapes that seem to be alive. It comes back as a Week 6 gadget idea, and it's the start of the [Simple Rules, Big Surprises](../../Other%20Courses/IDEAS.md#simple-rules-big-surprises) course idea.
- **Week 5:** the pins of the strip's Grove cable push straight into the breadboard (yellow data, red power, black GND, white not used); the new bits of wiring are the short wire across the gap and the two long wires joining the top and bottom rails. Brightness 40 or less, and the siren's flashes stay under 3 a second. The idea to talk about is **modes**: "what mode is it in now, and what makes it change?" Draw the three modes on paper with arrows if it helps.
- **Week 6:** no steps, so helpers matter most this week. Check every pair's paper plan before they build (one sentence, the parts, the pins, the test), and steer them towards something they can finish in the hour: two or three parts, not six. Watch for pin clashes (the page has a table). The big habit: **build and test one part at a time**. Leave the gadgets running for families at pickup. Point out where it leads next: [micro:bits: Python Robotics](../3%20-%20Microbits%20-%20Python%20Robotics/README.md).

## A note on words
The same as the other courses (see the [Intro Scratch Course](../../Intro%20Scratch%20Course/teacher_guide.md#a-note-on-words)): say **"they"** about a student, or use their name, and **"your family"** rather than "your mum and dad".

## Before the course
- **At most 12 students in a class** (safeguarding rules). In pairs, that's 6 kit boxes, plus a spare.
- **Ask the Club Manager to send families the [student page](students.md) link.** Only the Club Manager contacts families (safeguarding rules), so don't email them yourself. Mention there are no logins: students carry on at home with a Share link, scanned as a QR code or copied onto paper ([Keeping your projects](../saving.md)).
- **Buy the kit** ([BOM.md](BOM.md)) and check every kit box is complete, with hammer headers on pins 19 and 20 (see [KIT.md](KIT.md)).
- Work out the pairs: students who'll get on, mixing confidence levels where you can.

## Before each class
Set up the laptops before students arrive. They're the school's, and live in the charging trolley, which can't come to the tables, so a laptop that runs out in class can't go back in.
1. **Check each laptop's battery.** If one is low, leave it in the trolley to charge and take another.
2. **Log in** and open this week's page in Chrome or Edge.
3. **Put the club's USB-C laptop chargers out** (once we have them: see [CUPBOARD.md](../../CUPBOARD.md#to-buy-for-the-club)), ready for any laptop that runs low during class.
