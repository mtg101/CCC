# micro:bits: micro:bit to Pico: Assistant's Guide
For the teacher and assistants: how each class runs, helping with circuits and Python, and notes week by week. Back to the [course summary](README.md) (students' and families' page too)

> **A plan, not a course yet (1 January 2027).** Weeks 1 and 2 are drafted, and this guide covers them. Weeks 3 to 6 (the Pico) are a [sketch on the course page](README.md#the-plan-and-whats-still-open): their notes get written here with their pages.

## Why it's built like this
Blocks to Python already did radio and MicroPython, so this course doesn't teach them again: it uses them. It moves fast (students raced through the tutorials in the one-off micro:bit class we ran in December 2026), so Week 1 covers lights, buttons and a knob together, and Week 2 adds a screen and a game controller.

Then the same circuits move to a **Raspberry Pi Pico** (Weeks 3 and 4). Doing something twice on two computers is the lesson: the Python stays the same, and the names for the pins change, so students see which part is the language and which part is the machine. The micro:bit has everything built in (lights, buttons, sensors, radio); the Pico is bare, so every part is wired on. Weeks 5 and 6 are where the Pico goes further: something a micro:bit can't do, then a first look at C.

It was Python Hackers until 1 January 2027. Its robots and its hacking weeks aren't in this course: the best of them went into Blocks to Python (the alarm, the ciphers, the robot as a demo), and the rest is [parked](python_hackers/README.md). Left out on purpose: **servos** (they can make the micro:bit restart) and **cameras** (we never take or keep photos of students).

Every page has a wiring diagram for each of its circuits. The big ones (the game controller) are drawn step by step, a few wires at a time: in each step the wires already in are faded and the new ones glow, so pairs check only the glowing ones.

## Nothing is installed on the laptops
The laptops are the school's, so every editor is a web page (decided 1 January 2027): python.microbit.org for the micro:bit weeks, and a web editor for the Pico, still to be tried on a school laptop. If a week needs something a browser can't do, the fallback is the club's Raspberry Pis, when the club's Python course isn't using them. See [the editors](README.md#the-editors-nothing-installed).

## Which Python (Weeks 1 and 2)
- **MicroPython,** in the micro:bit Python editor (https://python.microbit.org/): the real Python that Blocks to Python ends with, so this course carries straight on from it. Programs are one `while True:` loop that checks things (`button_a.was_pressed()`), not MakeCode's events.
- **The drivers:** MicroPython has no extensions, so the course has its own **drivers** (code that knows how to talk to a part) in [drivers/](drivers/). This course uses one, `oled` for the screen (the other two, `robot` and `ir`, are from Python Hackers, and still in the starter). Students get them in **the starter**, [drivers/hackers.hex](drivers/hackers.hex) (it keeps its old name): in Week 2, the class starts with **Import** on the editor's **Home** page, then `hackers.hex` (a fresh one each class: a **hackers** project already under **My projects** may be someone else's, from another class on that laptop). A pair whose code says there's no module called `oled` started without it. The drivers are ours (GPL); `make_starter.js` in `Microbit/tools/code_tests/` rebuilds the starter after a driver changes.
- **The simulator** runs every program, but has none of the parts: the screen driver **prints** what would be on the screen (click **Show serial**), and every pin reads 0 (so a button looks pressed). So it checks the code, and the real micro:bit checks the circuit.
- **Sounds always have `pin=None`** (`music.pitch(880, 200, pin=None)`): without it, sound comes out of pin 0 as well as the speaker, and upsets whatever's on pin 0.
- Typing a dot after `oled` or a pin shows the choices.
- **Taking code home:** the editor has no share links, and projects stay in that laptop's browser, so a different laptop next week won't have them. Instead, at the end of every class, students copy their code (click in it, **Ctrl+A**, **Ctrl+C**), paste it into our **take-your-code-home page**, [mtg101.github.io/CCC/code](https://mtg101.github.io/CCC/code), in a new tab, click **Make the QR code**, and scan it with a phone (a family's at pickup works too). The code is packed inside the link (nothing uploaded or stored). A long program comes as a few QR codes (**Next QR code**): scan them all with the same phone, and its page joins them. At home, the page spots code that imports `oled` and says to start from the starter (it offers `hackers.hex` to download) instead of a new project. Leave the QR code on the screen until it's scanned. Step by step, with pictures: [saving.md](../saving.md#the-microbit-python-editor-pythonmicrobitorg-take-your-code-home). No phone at pickup? Everything on the week's pages can be typed in again at home.

## How every class works
Built on [the Scratch 2026-11 learnings](../../Scratch%202026-11/learnings.md):

| Time | What | Notes |
|---|---|---|
| As each pair arrives | **Welcome + Start here** | "Grab your kit box and a micro:bit, open this week's page (short link on the TV), and build the Start here step." 30 seconds, no big intro. |
| First 10–15 minutes | **Everyone gets a win** | The Start here step is a small circuit and a few lines of Python. Assistants go round checking wiring hole by hole. |
| Most of the hour | **Warm up, big project, then More** | Pairs work through the week's **Today** list in order: a **warm up** of a step or two, then **this week's big project** under its own heading, with its picture (a "Coming up, at the end" line at the top says what it is). Each step opens its own page (in [tutorials/](tutorials/)), with its wiring and code, and has a **Talk about** line under it on the handout: the idea that matters in that step. Ask the pair about it before they move on, as well as a "change it" question. Then **More**: each week's challenges page, with quick changes, challenges getting harder, then **More to try**. More than anyone can finish, on purpose: wiring is slow for some pairs and quick for others, and fast pairs should never run out. |
| Last 5 minutes | **Take your code home, pack up, show your family** | Each pair makes a QR code of its code on the [take-your-code-home page](https://mtg101.github.io/CCC/code) (see [Which Python](#which-python-weeks-1-and-2)), to scan at pickup. Every part back in the box (count the LEDs!). Encourage students to show their family at pickup. No show and tell to the class. |

**In pairs** every week: one builds, one types, then swap each step. Watch for one person doing everything.

**Trickle-in friendly:** pairs arrive over the first 10 minutes or more, so there's no big intro. Every page has the full wiring for its own circuits, so a pair who missed last week starts at this week's Start here step like everyone else. A latecomer joins a pair as a three, or pairs with another latecomer.

**No headphones:** the micro:bits beep, and that's fine.

## Every week: the "change it" questions
When a pair says "we're done", ask one of these before pointing them at the challenges:
- What happens if you change *that number*? Guess first, then try it.
- What would happen with the part on a different pin? What else would you have to change?
- What does that line do? What happens if you take it out?
- What would make it more like the real thing (a real crossing)?
- How would you **test** it, to be sure it works every time?

**Fast feedback:** the simulator runs the code before the circuit's finished, and `print` shows what it's doing (the screen driver prints the screen's words there too). It can't light LEDs or read the parts, so send it to the micro:bit often.

## Helping with circuits
Most problems are one of these, roughly in this order:
1. **The LED's the wrong way round.** Long leg towards the pin. Flip it first.
2. **One hole out.** Check each leg and wire against the diagram, hole by hole. In a step-by-step build, check the glowing wires of the step they're on.
3. **The micro:bit isn't pushed all the way into the breakout.**
4. **No 0V wire** to the − line, so there's no loop.
5. **A part in the same line of five as both its legs** (an LED or resistor across a single line does nothing).
6. **Code on the wrong pin** (`pin1` in the code, pin 2 on the board).

**Safety:** unplug the USB cable before changing wires. Never wire 3V straight to 0V. Nothing here gets hot or uses more than 3 V, but a short circuit can make the micro:bit restart.

Let them drive: point at the hole, don't move the wire for them.

Still not working, and it looks right? The club's [multimeter](../1%20-%20Microbits%20-%20Blocks%20to%20Python/multimeter.md) finds a broken lead or a dead part.

## Debugging: circuit or code?
The habit this course teaches (Week 1's "Circuit or code?" section, and every week after) is to find out **where** the bug is before changing anything:
1. **The code:** add a `print` and run it in the simulator: does it say the pin's on? Then the code's doing what it says.
2. **The circuit:** does the part work with a tiny program you know is right (Week 1's blink, on that pin)? Then the circuit's fine.
3. **What the micro:bit sees:** `print("button", pin8.read_digital())` on the real micro:bit, cable in, then **Show serial**: the same `print` they used in Blocks to Python. The screen's driver prints a warning there when it can't hear its part (**No screen found**): that's the circuit.

When a pair says "it doesn't work", ask "circuit or code? How could you find out?" before you look at anything yourself.

## Helping with Python
Most problems are spaces at the start of a line (indentation), a missing `:` or `)`, or a capital letter in the wrong place. The editor underlines the line in red: hover over it. An error while it runs shows under the simulator (or in **Show serial**, cable in), with the line number. Also common: no `import` at the top (`music`, `oled`), or a project that wasn't opened from the starter.

## Week by week, for assistants
- **Week 1:** the breadboard is new to most, so as each pair arrives, show them the "Your kit" section and how the holes join inside. (Some will have tried one in Blocks to Python's More: pair them with someone who hasn't.) One builds, one types, then swap. It's a full page (blink, the colour knob, traffic lights, then the big project, the crossing) on purpose: fast pairs fly, and a pair that only reaches the traffic lights has still learned the breadboard, `def` and `print`. The **colour knob** comes first: the first function (`colour(red, green, blue)`), `read_analog` and `write_analog`, and `print` to **Show serial**, which they'll use all course. The RGB LED's longest leg is −; `1023 - knob` makes one colour go down as the other goes up. Then the red LED goes back in for the **traffic lights**: `def lights(red, amber, green, wait)`, one function, four calls. **Circuit or code?** comes straight after the crossing: make sure every pair sees the button's 1 and 0 in **Show serial**.
- **Week 2:** the starter arrives (see [Which Python](#which-python-weeks-1-and-2)): check every pair opens `hackers.hex` and can see the drivers under **Files** on the left. The screen needs hammer headers on pins 19 and 20 (fitted before the course: see [KIT.md](KIT.md)). **Clear, draw, show:** nothing appears until `oled.show()`. A blank screen: **Show serial** with the cable in says **No screen found** if it's the wiring. `"Temp: " + str(...)` is the first idea: text and numbers have to be joined on purpose. The words and numbers page ends with **what a driver is** (code that talks to a part, so the program doesn't have to) and the three ways they arrive: built into MicroPython (`neopixel`, from Blocks to Python), as a MakeCode extension, or as a file in the project (ours). That idea comes back in Week 4, when the Pico needs a different driver for the same screen. The editor locks our drivers ("third-party module"): to read one, open it on GitHub from the page. Then the **controller**: four buttons, each wired like Week 1's crossing; the arrow test checks every button before the game. The Etch-a-Sketch brings in x and y (y goes **down**) and `min`/`max` to keep the pen on the screen. Fast pairs: the challenges end with Catch, a maze and Snake, and there's a big challenge, **Conway's Game of Life** (one of the club's students loves it): a long program to type, so only for pairs who've finished everything else. The idea to talk about is "complex things from simple rules". It's the start of the [Simple Rules, Big Surprises](../../Other%20Courses/IDEAS.md#simple-rules-big-surprises) course idea.
- **Weeks 3 to 6:** not written. The plan is on the [course page](README.md#the-plan-and-whats-still-open).

## A note on words
The same as the other courses (see the [Intro Scratch Course](../../Intro%20Scratch%20Course/teacher_guide.md#a-note-on-words)): say **"they"** about a student, or use their name, and **"your family"** rather than "your mum and dad".

## Before the course
- **At most 12 students in a class** (safeguarding rules). In pairs, that's 6 kit boxes, plus a spare that's also the assistants' demo kit (7 in all).
- **Ask the Club Manager to send families the [course page](README.md), by its short link, mtg101.github.io/CCC/mb-pico** (once the course is ready: the page is a plan for now). Only the Club Manager contacts families (safeguarding rules), so don't email them yourself. Mention there are no logins: python.microbit.org has no share links, so students take their code home as a QR code from our take-your-code-home page, mtg101.github.io/CCC/code, and a family's phone at pickup helps ([Keeping your projects](../saving.md)).
- **Buy the kit** ([BOM.md](BOM.md)) and check every kit box is complete, with hammer headers on pins 19 and 20 (see [KIT.md](KIT.md), which also has the assistant prep for each week).
- **Put MicroPython on every Pico,** and try the Pico's web editor on a school laptop.
- Work out the pairs: students who'll get on, mixing confidence levels where you can.

## Before each class
Set up the laptops before students arrive. They're the school's, and live in the charging trolley, which can't come to the tables, so a laptop that runs out in class can't go back in.
1. **Check each laptop's battery.** If one is low, leave it in the trolley to charge and take another.
2. **Log in** and open this week's page in Chrome or Edge.
3. **Put the club's USB-C laptop chargers out** (see [CUPBOARD.md](../../CUPBOARD.md#usb-c-power-supplies)), ready for any laptop that runs low during class.
4. **The big TV is a touchscreen**, handy for showing things, but the touch only works when your laptop's screen is **mirrored** (duplicated) to it, not **extended** onto it (on Windows: **Windows key + P**, then **Duplicate**). Showing a demo on it? Mirror the screen first.
