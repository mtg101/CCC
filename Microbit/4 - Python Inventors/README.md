# Python Inventors
![Under construction](../under_construction.svg)

> **Work in progress.** A first draft, not yet tried in class: none of the code or circuits has been tested (see [PLAN.md](../../PLAN.md#microbit-4-python-inventors)).

A 6-week course where the two follow-on courses meet: real circuits on a breadboard, coded in **Python**. LEDs and a button, a knob and a colour-mixing LED, a distance sensor, a screen, then two micro:bits talking by radio, ending in real **MicroPython**.

- Student page (share this one): [students.md](students.md)
- Each week's handout: [1: Traffic Lights in Python](week_1.md) · [2: Knobs and Colours](week_2.md) · [3: How Far, on Average?](week_3.md) · [4: A Screen Full of Words](week_4.md) · [5: Remote Sensing](week_5.md) · [6: Real MicroPython](week_6.md). Short links mtg101.github.io/CCC/mb4-1 to mb4-6; add `/tv` for the classroom TV (see [SHORT_LINKS.md](../../SHORT_LINKS.md)).
- Kit: the [micro:bit Inventors kit](../3%20-%20Microbit%20Inventors/KIT.md), nothing new. Its shopping list: [BOM.md](../3%20-%20Microbit%20Inventors/BOM.md).
- Wiring diagrams: the same circuits as micro:bit Inventors, so the handouts use [its diagrams](../3%20-%20Microbit%20Inventors/diagrams/).
- A head start for Weeks 4 and 5: [oled_sessions_notes.md](oled_sessions_notes.md), the screen lessons first written for Blocks to Python, then dropped there.
- Planning status and to-dos: [PLAN.md](../../PLAN.md#microbit-4-python-inventors)

## Who it's for, and where it fits
After the [Blocks course](../1%20-%20Microbit%20and%20Makecode%20Blocks/README.md), students go one of two ways: [micro:bit Blocks to Python](../2%20-%20Microbit%20Blocks%20to%20Python/README.md) (typing code, no kit) or [micro:bit Inventors](../3%20-%20Microbit%20Inventors/README.md) (the breadboard, in Blocks). This course is for students who've done **either**. One language in the class (Python), so students can help each other.

**Pairs, one of each.** Half the class knows the wiring, half knows the Python. Put an Inventors student with a Blocks to Python student wherever you can: each one is the expert for half the job, and teaches the other.

**It only runs with the Inventors kit**, so it needs that course's kit bought first. There's nothing extra to buy, and no no-kit versions of the lessons.

## The six weeks
| Week | Title | Quick win | Main build | New Python ideas |
|---|---|---|---|---|
| [1](week_1.md) | [Traffic Lights in Python](week_1.md) | Blink an LED in Python | Traffic lights with a function, then a crossing button | Pins in Python, `def` with inputs, `if` |
| [2](week_2.md) | [Knobs and Colours](week_2.md) | The knob on a bar graph | A colour knob on the RGB LED | Numbers and maths, `1023 - knob`, random colours |
| [3](week_3.md) | [How Far, on Average?](week_3.md) | Show the distance | A parking sensor, then smoothing out jumpy readings | `if`/`elif`/`else`, `for` loops, averages |
| [4](week_4.md) | [A Screen Full of Words](week_4.md) | "Hello!" on the screen | A dashboard: the knob, temperature and light, with labels | Strings, joining text and numbers |
| [5](week_5.md) | [Remote Sensing](week_5.md) | Send a number by radio | A distance sensor on one micro:bit, its reading on another's screen | Radio, events |
| [6](week_6.md) | [Real MicroPython](week_6.md) | The colour knob in MicroPython | Rebuild a gadget in MicroPython | `while True`, `pin1.read_analog()` and friends |

The circuits are the ones from micro:bit Inventors, with its wiring diagrams, so every page has the full wiring for its own circuits.

## Which Python
- **Weeks 1 to 5: MakeCode Python.** It has a simulator, and its extensions (the **sonar** distance sensor, the **SSD1306_OLED** screen) work in Python too. Anyone stuck can flip to **Blocks** to see their code as blocks: a lifeline for the Inventors students.
- **Week 6: MicroPython**, on https://python.microbit.org/, in the browser: nothing to install. No screen or distance sensor that week: in MicroPython they need extra files or fiddly timing code. The LEDs, button, knob and RGB LED all work with no extras.
- **If MakeCode writes a name a bit differently from the handout, trust MakeCode.** It updates its Python now and then. Typing a dot after `pins` or `OLED` shows the choices.

## How every class works
The same template as micro:bit Inventors (see [its README](../3%20-%20Microbit%20Inventors/README.md#how-every-class-works)): welcome and quick win as each pair arrives, everyone gets a win in the first 10–15 minutes, then the main build, "change it" and challenges, and pack up in the last 5 minutes. No show and tell to the class: encourage students to show their family at pickup.

**In pairs:** the Inventors student builds and the Python student types, then swap for the next step. By Week 3 both should be doing both.

**Helping with circuits:** the same checklist as [micro:bit Inventors](../3%20-%20Microbit%20Inventors/README.md#helping-with-circuits). **Helping with Python:** most problems are spaces at the start of a line (indentation), a missing `:` or `)`, or a capital letter in the wrong place. MakeCode underlines the line in red: hover over it.

## Week by week, for helpers
- **Week 1:** pairing is the most important thing this week. The Python students type, the Inventors students wire up, and both explain their half. `def lights(red, amber, green, wait)` is the big idea: one function, four calls.
- **Week 2:** the RGB LED's longest leg is −. The colour knob is maths: `1023 - knob` makes one colour go down as the other goes up.
- **Week 3:** the **sonar** extension has to be added in every new project (Extensions, search **sonar**). The simulator can't show a distance: download often. The average is the idea to talk about: why do the readings jump about, and why does adding five and dividing by five help?
- **Week 4:** the screen needs the **SSD1306_OLED** extension, and hammer headers on pins 19 and 20 (already fitted for micro:bit Inventors). No simulator for the screen, so download after every change. `"Knob: " + str(knob)` is the idea: text and numbers have to be joined on purpose.
- **Week 5:** **two pairs work together**, as a team of four: one pair builds the sensor end (Week 3's circuit), the other the screen end (Week 4's). Each team picks its own radio group number, different from every other team's.
- **Week 6:** python.microbit.org, in Chrome or Edge so **Send to micro:bit** works. The first send is slow (it puts MicroPython onto the micro:bit). Its simulator doesn't know about the breadboard, so send to the real one. Point out where it all leads next: [micro:bit Robotics](../5%20-%20Microbit%20Robotics/README.md) and the Raspberry Pi Pico, which both use MicroPython too.

## A note on words
The same as the other courses (see the [Intro Scratch Course](../../Intro%20Scratch%20Course/teacher_guide.md#a-note-on-words)): say **"they"** about a student, or use their name, and **"your family"** rather than "your mum and dad".

## Before the course
- **At most 12 students in a class** (safeguarding rules). In pairs, that's 6 of micro:bit Inventors' kit boxes, plus a spare.
- **Ask the Club Manager to send families the [student page](students.md) link.** Only the Club Manager contacts families (safeguarding rules), so don't email them yourself.
- Check the Inventors kit boxes are complete, with hammer headers still on pins 19 and 20 (see its [KIT.md](../3%20-%20Microbit%20Inventors/KIT.md)).
- Check python.microbit.org on the club's laptops: it opens, and **Send to micro:bit** works.
- Work out the pairs: one Inventors student and one Blocks to Python student each, where you can.

## Before each class
Set up the laptops before students arrive. They're the school's, and live in the charging trolley, which can't come to the tables, so a laptop that runs out in class can't go back in.
1. **Check each laptop's battery.** If one is low, leave it in the trolley to charge and take another.
2. **Log in** and open this week's page in Chrome or Edge.
3. **Put the club's USB-C laptop chargers out** (once we have them: see [CUPBOARD.md](../../CUPBOARD.md#to-buy-for-the-club)), ready for any laptop that runs low during class.

## After this course
- **[micro:bit Robotics](../5%20-%20Microbit%20Robotics/README.md)** (still an idea): robots that drive, follow lines and see walls, with the same distance sensor as their eyes, in Blocks or Python.
- **[Raspberry Pi Pico Electronics](../../Other%20Courses/IDEAS.md#raspberry-pi-pico-electronics)** (an idea): a different small computer, programmed in the same MicroPython as Week 6.
