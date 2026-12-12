# micro:bit Inventors
![Under construction](../under_construction.svg)

> **Work in progress.** A first draft, not yet tried in class or built for real: the circuits and code haven't been tested (see [PLAN.md](../../PLAN.md#microbit-3-microbit-inventors)).

A 6-week course where students build real circuits on a breadboard and control them with their micro:bit: LEDs, buttons, a knob, a colour-mixing LED, a distance sensor and a screen, ending with a gadget of their own. Everything they wire up is something the micro:bit doesn't already have: no light or temperature sensors on the breadboard, when the micro:bit has its own. Everything is coded in **MakeCode Blocks**, which they already know: the new thing each week is the electronics, not the code.

- Student page (share this one): [students.md](students.md)
- Each week's handout: [1: Your Own Buttons](week_1.md) · [2: Pedestrian Crossing](week_2.md) · [3: Dimmers, Knobs and Colours](week_3.md) · [4: How Far Away?](week_4.md) · [5: Words on a Screen](week_5.md) · [6: Invent a Gadget](week_6.md). Short links mtg101.github.io/CCC/mb3-1 to mb3-6; add `/tv` for the classroom TV (see [SHORT_LINKS.md](../../SHORT_LINKS.md)).
- Kit list: [KIT.md](KIT.md) · Shopping list (draft): [BOM.md](BOM.md)
- Wiring diagrams: [diagrams/](diagrams/), drawn by [../tools/draw_wiring.py](../tools/draw_wiring.py). Change a circuit in the script, then run `python Microbit/tools/draw_wiring.py` from the top folder. Never edit the pictures by hand.
- Planning status and to-dos: [PLAN.md](../../PLAN.md#microbit-3-microbit-inventors)

## Who it's for, and where it fits
For students who've done [Intro to micro:bit with MakeCode Blocks](../1%20-%20Microbit%20and%20Makecode%20Blocks/README.md). Its Week 6, clipping a light strip on with crocodile clips, is the taster; this course is the whole meal.

After the Blocks course, students go one of two ways: **this course** (the breadboard, staying in Blocks) or [micro:bit Blocks to Python](../2%20-%20Microbit%20Blocks%20to%20Python/README.md) (typing code, no kit). One language per class, so students can help each other. The two meet later in [Python Inventors](../4%20-%20Python%20Inventors/README.md).

**We only run it with all the kit** (about £240 for a class in pairs: see [BOM.md](BOM.md)). So there are no no-kit versions of the lessons.

## The six weeks
| Week | Title | Quick win | Main build | New parts |
|---|---|---|---|---|
| [1](week_1.md) | [Your Own Buttons](week_1.md) | Blink one LED | An LED you switch with your own button | Breakout, breadboard, LED, resistor, button |
| [2](week_2.md) | [Pedestrian Crossing](week_2.md) | Three LEDs | UK traffic lights, then a crossing with a button and a beeping green man | Amber and green LEDs |
| [3](week_3.md) | [Dimmers, Knobs and Colours](week_3.md) | Fade an LED | A knob that drives a bar graph, a dimmer switch, then mixing any colour | Potentiometer, RGB LED |
| [4](week_4.md) | [How Far Away?](week_4.md) | How far is your hand? | A parking sensor, then an intruder alarm | Ultrasonic distance sensor |
| [5](week_5.md) | [Words on a Screen](week_5.md) | "Hello!" on the screen | A labelled sensor reading | OLED screen |
| [6](week_6.md) | [Invent a Gadget](week_6.md) | Pick a gadget | Build it, one bit at a time | Anything from the box |

Each week builds on the last, but every page has the full wiring for its own circuits, so a student who missed a week can still start.

## How every class works
Same template as the Blocks course, built on [the Scratch 2026-11 learnings](../../Scratch%202026-11/learnings.md):

| Time | What | Notes |
|---|---|---|
| As each pair arrives | **Welcome + quick win** | "Grab your kit box and a micro:bit, open this week's page (short link on the TV), and build the quick win." 30 seconds, no big intro. |
| First 10–15 minutes | **Everyone gets a win** | The quick win is a small circuit and a few blocks. Helpers go round checking wiring hole by hole. |
| Most of the hour | **Main build, change it, challenges** | Pairs work down the page. When something works, ask a "change it" question before they move on. |
| Last 5 minutes | **Pack up, show your family** | Every part back in the box (count the LEDs!). Encourage students to show their family at pickup. No show and tell to the class. |

**In pairs:** one builds, one codes, then swap each step. Watch for one person doing everything.

**Fast feedback:** MakeCode's simulator shows the pins switching on and off, so the code can be checked before the circuit's finished. (The simulator can't show the OLED screen in Week 5: that week, the real screen is the feedback.)

## Helping with circuits
Most problems are one of these, roughly in this order:
1. **The LED's the wrong way round.** Long leg towards the pin. Flip it first.
2. **One hole out.** Check each leg and wire against the diagram, hole by hole.
3. **The micro:bit isn't pushed all the way into the breakout.**
4. **No 0V wire** to the − line, so there's no loop.
5. **A part in the same line of five as both its legs** (an LED or resistor across a single line does nothing).
6. **Code on the wrong pin** (P1 in the code, pin 2 on the board).

**Safety:** unplug the USB cable before changing wires. Never wire 3V straight to 0V. Nothing here gets hot or uses more than 3 V, but a short circuit can make the micro:bit restart.

Let them drive: point at the hole, don't move the wire for them.

## Week by week, for helpers
- **Week 1:** the "Out of the screen" and "Your kit" sections on the page are the intro. Don't read them out: go round and show each pair the breadboard picture as they start. **Pull up** on pin 8 is the tricky idea: the button reads 0 when pressed.
- **Week 2:** the beeping can make the red LED flicker (sound also goes out of pin 0); the page has the fix. The crossing is a big step: help pairs plan the order on paper first.
- **Week 3:** analog write (0 to 1023) is new. Knobs vary: check the leg spacing of the ones we buy, and redraw the diagram if it's different. The RGB LED is the "wow": point out that every screen in the room works the same way, and bring a magnifying glass if you have one, to look at the TV. Check its legs: the longest is −, and ours go red, −, green, blue.
- **Week 4:** the **sonar** extension, and the sensor's pin labels: check them before it's wired. The simulator can't show a distance, so download often. If a sensor gives 0 or nonsense, check it's getting power (3V to VCC) and that TRIG and ECHO aren't swapped.
- **Week 5:** the screen needs hammer headers on pins 19 and 20 (fitted by helpers before Week 1) and the **SSD1306_OLED** extension. Check each screen's pin labels before it's wired. No simulator this week, so download often.
- **Week 6:** the gadgets are a menu, not a test. No "press as fast as you can" games: excited students bash the buttons and break them. Pairs who finish early add a sound, a score or radio. Some pairs will want the light strip: it needs pin 0, so other parts come off it.

## A note on words
The same as the other courses (see the [Intro Scratch Course](../../Intro%20Scratch%20Course/teacher_guide.md#a-note-on-words)): say **"they"** about a student, or use their name, and **"your family"** rather than "your mum and dad".

## Before the course
- **At most 12 students in a class** (safeguarding rules). In pairs, that's 6 kit boxes, plus a spare (see [KIT.md](KIT.md)).
- **Ask the Club Manager to send families the [student page](students.md) link.** Only the Club Manager contacts families (safeguarding rules), so don't email them yourself.
- Do the helper prep in [KIT.md](KIT.md#helper-prep): hammer headers, then check every part.

## Before each class
Set up the laptops before students arrive. They're the school's, and live in the charging trolley, which can't come to the tables, so a laptop that runs out in class can't go back in.
1. **Check each laptop's battery.** If one is low, leave it in the trolley to charge and take another.
2. **Log in** and open this week's page in Chrome or Edge.
3. **Put the club's USB-C laptop chargers out** (once we have them: see [CUPBOARD.md](../../CUPBOARD.md#to-buy-for-the-club)), ready for any laptop that runs low during class.

## After this course
- **[Python Inventors](../4%20-%20Python%20Inventors/README.md)** (a first draft): the same breadboard parts, coded in Python. Best after [micro:bit Blocks to Python](../2%20-%20Microbit%20Blocks%20to%20Python/README.md) too.
- **[micro:bit Robotics](../5%20-%20Microbit%20Robotics/README.md)** (a placeholder, still an idea): motors and servos, with the distance sensor as the robot's eyes.
