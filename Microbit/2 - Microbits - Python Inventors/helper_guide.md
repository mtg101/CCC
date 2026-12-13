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
| Most of the hour | **Work down the page, change it, challenges** | Pairs work down the page. When something works, ask a "change it" question before they move on. Every week ends with seven challenges, getting harder, then **More to try**: seven more, in no order, some using the micro:bit's own sensors and some with another pair by radio. More than anyone can finish, on purpose: wiring is slow for some pairs and quick for others, and fast pairs should never run out. |
| Last 5 minutes | **Pack up, show your family** | Every part back in the box (count the LEDs!). Encourage students to show their family at pickup. No show and tell to the class. |

**In pairs:** one builds, one types, then swap each step. Watch for one person doing everything.

**Trickle-in friendly:** pairs arrive over the first 10 minutes or more, so there's no big intro. Every page has the full wiring for its own circuits, so a pair who missed last week starts at this week's quick win like everyone else. A latecomer joins a pair as a three, or pairs with another latecomer.

**No headphones:** the micro:bits beep, and that's fine.

## Every week: the "change it" questions
When a pair says "we're done", ask one of these before pointing them at the challenges:
- What happens if you change *that number*? Guess first, then try it.
- What would happen with the part on a different pin? What else would you have to change?
- What does that line do? What happens if you take it out?
- What would make it more like the real thing (a real crossing, a real alarm)?
- How would you **test** it, to be sure it works every time?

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

## Debugging: circuit or code?
The habit this course teaches (Week 1's "Circuit or code?" section, and every week after) is to find out **where** the bug is before changing anything:
1. **The code:** does the simulator light the right pin? Then the code's doing what it says.
2. **The circuit:** does the part work with a tiny program you know is right (Week 1's blink, on that pin)? Then the circuit's fine.
3. **What the micro:bit sees:** `serial.write_value("name", value)`, then **Show data** under the simulator (**Device** for the real micro:bit, cable in) draws a live graph. It's the MakeCode version of the `print` they used in Blocks to Python, and it's how Week 3 shows why averaging helps.

When a pair says "it doesn't work", ask "circuit or code? How could you find out?" before you look at anything yourself. Weeks 5 and 6 add **test tables**: write down what it should do, test every row, and run them all again after any change.

## Helping with Python
Most problems are spaces at the start of a line (indentation), a missing `:` or `)`, or a capital letter in the wrong place. MakeCode underlines the line in red: hover over it.

## Week by week, for helpers
- **Week 1:** the breadboard is new, so as each pair arrives, show them the "Your kit" section and how the holes join inside. One builds, one types, then swap. `def lights(red, amber, green, wait)` is the big idea: one function, four calls. **Circuit or code?** comes straight after the crossing: make sure every pair sees the button's 1 and 0 on the **Show data** graph, because they'll use that trick all course. The challenges run from a 3-second wait to a crossing that remembers a press.
- **Week 2:** the RGB LED's longest leg is −. The colour knob is maths: `1023 - knob` makes one colour go down as the other goes up. Get them graphing the knob early (it works in the simulator too). Challenge 7, find the secret colour, uses `abs()`: "how far away, whichever side".
- **Week 3:** the **sonar** extension has to be added in every new project (Extensions, search **sonar**). The simulator can't show a distance: download often. The average is the idea to talk about: why do the readings jump about, and why does adding five and dividing by five help? The **Show data** graph makes it visible: a flat line with spikes, then a smoother line after averaging. **Testing with a ruler** (10, 20 and 50 cm) is their first real test: expected against actual, written down.
- **Week 4:** the screen needs the **SSD1306_OLED** extension, and hammer headers on pins 19 and 20 (fitted before the course: see [KIT.md](KIT.md)). No simulator for the screen, so download after every change. A blank screen: the tick test on the page (if the tick shows, the code's running, so it's the wiring). `"Knob: " + str(knob)` is the idea: text and numbers have to be joined on purpose. For the fastest pairs there's a big challenge, **Conway's Game of Life** on the screen (one of the club's students loves it). It's a long program to type, so it's only for pairs who have finished everything else. The idea to talk about is "complex things from simple rules": three rules, and shapes that seem to be alive. It comes back as a Week 6 gadget idea, and it's the start of the [Simple Rules, Big Surprises](../../Other%20Courses/IDEAS.md#simple-rules-big-surprises) course idea.
- **Week 5:** the pins of the strip's Grove cable push straight into the breadboard (yellow data, red power, black GND, white not used); the new bits of wiring are the short wire across the gap and the two long wires joining the top and bottom rails. Brightness 40 or less, and the siren's flashes stay under 3 a second. The idea to talk about is **modes**: "what mode is it in now, and what makes it change?" Draw the three modes on paper with arrows if it helps. **Test it, like a real alarm company** is the software-engineering idea of the week: a test table, written down, and **all** of it run again after every change ("did my new bit break an old bit?"). Check pairs actually tick the rows on paper, and add rows for each challenge.
- **Week 6:** no steps, so helpers matter most this week. Check every pair's paper plan before they build (one sentence, the parts, the pins, the test), and steer them towards something they can finish in the hour: two or three parts, not six. Watch for pin clashes (the page has a table). The big habit: **build and test one part at a time**, with a test table like Week 5's. **When it doesn't work** lists their debugging tools from the course. Pairs who finish can write a user guide, or swap and test another pair's gadget against its test table. End by pointing out they worked like real engineers: idea, plan, tests, one part at a time, debugging, in pairs. Leave the gadgets running for families at pickup. Point out where it leads next: [micro:bits: Python Robotics](../3%20-%20Microbits%20-%20Python%20Robotics/README.md).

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
