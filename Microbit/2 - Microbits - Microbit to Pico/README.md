# micro:bits: micro:bit to Pico
![Under construction](../under_construction.svg)

**Short link to this page: [mtg101.github.io/CCC/mb-pico](https://mtg101.github.io/CCC/mb-pico)** ([TV version](https://mtg101.github.io/CCC/mb-pico/tv))

> **Work in progress: a plan, not a course yet (1 January 2027).** This was Python Hackers until 1 January 2027, when most of what was best in it had gone into Blocks to Python. Weeks 1 and 2 are drafted (they were Python Hackers' first two weeks: every program runs in python.microbit.org's simulator, but the circuits haven't been tried on real parts). Weeks 3 to 6 are only a sketch, below: no pages, and nothing tried on a real Pico. What's to do is in [PLAN.md](../../PLAN.md#microbit-2-microbit-to-pico).
>
> **On hold (decided 29 December 2026):** Blocks to Python runs at least twice before the club runs a follow-on course, and nothing more is bought for this one until then.

A 6-week course after [micro:bits: Blocks to Python](../1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md), for students who can already type a little Python. It starts on the **BBC micro:bit** (BBC as in the British Broadcasting Corporation: [why](../README.md#why-bbc)) and ends on a **Raspberry Pi Pico**: a small, cheap, bare computer on a board the size of a stick of chewing gum, made in the UK by the people who make the Raspberry Pi.

The idea is one journey, in three steps:
1. **Real circuits, on the micro:bit** (Weeks 1 and 2): lights, buttons, a knob and a tiny screen on a breadboard, in the same Python editor Blocks to Python ends with.
2. **The same circuits, on the Pico** (Weeks 3 and 4): a second small computer, with nothing built in, so every part is wired on. The Python is the same language, but the names for the pins are new: students find out which part is Python and which part is the machine.
3. **Where the Pico goes further** (Weeks 5 and 6): something a micro:bit can't do (a bigger, colour screen), then something Python is too slow for, in **C**, the language MicroPython itself is written in.

## The six weeks
| Week | What | On | In | Where it's got to |
|---|---|---|---|---|
| 1 | [**Lights, Buttons and Knobs**](https://mtg101.github.io/CCC/mb-pico-1) ([Markdown](week_1.md)): blink an LED, a knob mixing colours, traffic lights with a function, then a pedestrian crossing | micro:bit, breadboard | MicroPython, python.microbit.org | Drafted |
| 2 | [**A Screen of Your Own**](https://mtg101.github.io/CCC/mb-pico-2) ([Markdown](week_2.md)): "Hello!" on a tiny screen, what a driver is, a four-button game controller and an Etch-a-Sketch | micro:bit, breadboard | MicroPython, python.microbit.org | Drafted |
| 3 | **Meet the Pico:** blink its own light, then Week 1's traffic lights, crossing and colour knob again on the Pico's breadboard. The same ideas, with new names: `Pin(15, Pin.OUT)` where the micro:bit had `pin0` | Pico, breadboard | MicroPython, a web editor | Sketch |
| 4 | **The Screen, Again:** Week 2's screen and game controller on the Pico. What has to change to move a program from one computer to another, and what doesn't | Pico, breadboard | MicroPython, a web editor | Sketch |
| 5 | **More Than a micro:bit:** a bigger colour screen, and a game on it (or [another of these](#week-5-what-a-microbit-cant-do)) | Pico | MicroPython, a web editor | Ideas |
| 6 | **Down to C:** the same blink in C, then a race: one picture drawn by Python and by C. Why C is faster, and why programmers still mostly pick Python | Pico | C ([how is still to find out](#week-6-c)) | Ideas |

Weeks 1 and 2's titles open the handouts as web pages, as students see them in class (add `/tv` for the classroom TV, like [mb-pico-1/tv](https://mtg101.github.io/CCC/mb-pico-1/tv)). Edit the Markdown: the web pages are built from it (see [SHORT_LINKS.md](../../SHORT_LINKS.md)).

## The plan, and what's still open
Nothing in this section has been tried. It's written from what we know of the Pico, to be checked on a real one.

### The editors: nothing installed
The laptops are borrowed from the school, so **nothing gets installed on them** (decided 1 January 2027): they're the school's to manage, and what's on them can change from week to week. Everything has to run in a browser first.

| For | On the school's laptops (a browser only) | On the club's Raspberry Pis (we can install what we like) |
|---|---|---|
| **micro:bit, MicroPython** (Weeks 1 and 2) | [python.microbit.org](https://python.microbit.org/), as in Blocks to Python | |
| **Pico, MicroPython** (Weeks 3 to 5) | [ViperIDE](https://viper-ide.org/): a web editor that talks to the Pico through the USB cable, in Chrome or Edge, with no account. To try on a school laptop. No simulator, unlike python.microbit.org | [Thonny](https://thonny.org/), the editor Raspberry Pi's own Pico guides use (it comes with Raspberry Pi's own system) |
| **Pico, at home with no Pico** | [Wokwi](https://wokwi.com/): a pretend Pico in the browser, with a breadboard and parts to wire up on screen | |
| **Pico, C** (Week 6) | Wokwi runs C on its pretend Pico. Getting C onto a real Pico from a browser: still to find out | Raspberry Pi's own C kit for the Pico, or the Arduino editor: both need installing |

The club's **Raspberry Pis** (small computers with their own screens, keyboards and mice, in the [cupboard](../../CUPBOARD.md#raspberry-pis-at-least-8)) are used by the club's Python course, run by another teacher. They're the fallback for anything a browser can't do, as long as the two courses aren't on at the same time.

Unlike a micro:bit, a Pico needs MicroPython put on it once (a file dragged onto it) before any editor can talk to it: a job for before the course.

### Week 5: what a micro:bit can't do
The Pico has about twice the speed and memory of a micro:bit, two processors, 26 pins that are all free (most of the micro:bit's are shared with its lights and buttons), and room for much bigger programs. Ideas for the week, the first the favourite:
- **A bigger, colour screen.** The tiny screen of Weeks 2 and 4 is one colour and 128 dots wide. A colour screen a few times the size needs more memory than a micro:bit's Python has, and the Pico's MicroPython has the drawing code built in. A game with colours, or the Game of Life filling the screen. Which screen is still to choose: it must push or plug in (no soldering).
- **Two things at once, really.** The Pico has two processors, so one can play a tune while the other runs the game.
- **Pretend to be a keyboard.** Plugged into a laptop, a Pico can say it's a keyboard or a mouse: a button that types a whole sentence, or a game controller for a real game. (To check first, with the school: is it all right on their laptops?)
- **Lots of lights, perfectly timed.** The Pico can run tiny programs of its own just for timing signals, which is how it drives long light strips without a flicker.

### Week 6: C
MicroPython reads a program a line at a time as it runs, which is easy and slow. C is turned into the processor's own instructions before it runs (**compiled**), which is fiddly and fast. Ideas for the week:
- **The same blink, in C:** to see what's different: types, brackets and semicolons, and a wait while it compiles.
- **The race:** one picture that takes a lot of sums (the Mandelbrot set, or the Game of Life on Week 5's screen), drawn by the MicroPython program and by the C one, timed. Then why: what Python does for you on every line, and what C makes you say yourself.
- **A halfway step, still in Python:** MicroPython can compile a single function if it's told what type each number is. The same editor, much faster, and it shows why types matter. Worth having ready in case C can't be got onto a real Pico in class.
- **MicroPython is a C program:** the file put on each Pico before the course was written in C. Afterwards, MicroPython has to be put back on.

The hard part is the tools, not the lesson. From a browser, with nothing installed, C runs on Wokwi's pretend Pico; whether it can go from there onto a real one is to find out. The other way is a class on the club's Raspberry Pis.

### To find out first
- **What's in the club's 10 Pico kits** (Kuro to look: the bag of small parts, and that all 10 match).
- **A web editor on a school laptop:** does ViperIDE find a real Pico, and do the school's filters let it (and Wokwi) through?
- **C from a browser onto a real Pico,** or a class on the Raspberry Pis: which model they are, what's on them, and when the Python course uses them.
- **Which colour screen** for Week 5: its price, its pins already fitted, and a driver for it.
- **The screen driver:** `oled.py` is written for the micro:bit. The Pico needs its own (MicroPython has one to copy on).
- **Testing the Pico's code automatically:** our code tests use python.microbit.org's simulator, which doesn't do Picos.
- **Taking code home:** the [take-your-code-home page](https://mtg101.github.io/CCC/code) takes any text, so Pico code can go home as a QR code. What families open it in at home (Wokwi, probably) needs its own steps.

## For students: how Weeks 1 and 2 work
Each week has its own page, in the table above: open this week's one in class (an assistant will show its short link on the TV).

1. **Start here:** build this week's first circuit and type its code as soon as you sit down. It's on this week's page.
2. **Today:** a warm up, then the week's **big project**, in order. Each step opens its own page, and builds on the last. Under each step, **Talk about** is something to talk over with your partner before you move on: it's how you find out why it matters.
3. **Change it, then More:** when it works, change the *code* to make it do something different. Then try the week's More page: challenges, getting harder as you go down, and more than anyone can finish.
4. **Try it in the simulator** on the right of the editor first, then **Send to micro:bit**.

### Working in pairs
Every week.
1. **Agree the plan and the test:** "we'll wire the knob to pin 1, and test it by turning it and watching the colour change".
2. **One of you builds, the other types.** Then swap for the next step.
3. **Stuck?** Talk to each other first, then ask an assistant together.

## Python tips
- **Spaces at the start of a line matter.** Everything inside a `def`, `if` or `for` is pushed in by the same amount. The editor does it for you when you press Enter after a `:`.
- **Type a dot** after `pin0` or `oled`, and a list of everything it can do pops up.
- **A red line under your code?** Hover over it to see what's wrong. Usually it's a missing `:` or `)`, or a capital letter.
- **It stopped with an error?** The simulator (or **Show serial**, with the cable in) says which line. Read the last line of the message first.
- **"No module named oled"?** Open [the starter](drivers/hackers.hex) first (on the editor's **Home** page: **Import**, `hackers.hex`), then type your code.
- **See what the micro:bit sees:** `print("knob", knob)` sends it to the laptop. Click **Show serial** under the simulator to see it, from the simulator or your real micro:bit (cable in).

## Breadboard tips
- **Unplug the USB cable before you change any wires.** Plug it back in when you're done.
- **LEDs only work one way round.** Long leg towards the pin, short leg (the flat side) towards 0V.
- **One hole out is the most common mistake.** Check each leg and wire against the diagram, hole by hole: **h3** means row h, column 3. Big circuits are drawn step by step: the faded wires are already in, and the glowing ones are this step's.
- **Never wire 3V straight to 0V** with nothing in between.
- **Not working? Circuit or code?** Check the code with `print` in the simulator. Check the circuit with a tiny program you know works, like the Week 1 blink. Then you know where to look.
- At the end, put every part back in the kit box, so it's all there next week.

## Keep going at home
- **Carry on with your class projects:** python.microbit.org has no share links, so before you go, paste your code into our **take-your-code-home page**, [mtg101.github.io/CCC/code](https://mtg101.github.io/CCC/code), and scan the QR code it makes with a phone. Nothing is uploaded: your code is inside the link. At home, open the link on a computer: it shows your code, and says to start from [the starter](drivers/hackers.hex) if it uses the drivers. Step by step: [Keeping your projects](../saving.md#the-microbit-python-editor-pythonmicrobitorg-take-your-code-home).
- You don't need your own micro:bit: the **simulator** on https://python.microbit.org/ is free (it prints what would be on the screen).
- **Want your own micro:bit?** Get a **micro:bit V2 Go** kit: the micro:bit with a USB cable and a battery pack, about **£18 plus postage**, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack).
- For circuits too, add a breakout board and a starter pack of LEDs, resistors and buttons:
  - https://kitronik.co.uk/collections/coding/microbit-and-accessories/accessories-for-the-bbc-micro-bit
  - https://thepihut.com/collections/micro-bit-kits-bundles

## Links
- **Assistant's guide** (how each class runs, helping with circuits and Python, before the course, week by week): [assistant_guide.md](assistant_guide.md)
- **Taking code home** (no logins): our **take-your-code-home page**, [mtg101.github.io/CCC/code](https://mtg101.github.io/CCC/code): paste the code in and scan its QR code with a phone (nothing uploaded); at home it says to start from the course's starter, for the drivers. Step by step: [Keeping your projects](../saving.md#the-microbit-python-editor-pythonmicrobitorg-take-your-code-home).
- Kit list: [KIT.md](KIT.md) · Shopping list (draft): [BOM.md](BOM.md) · Trying it on real parts: [device_tests.md](device_tests.md) · What Kuro's bought so far: [PURCHASES.md](PURCHASES.md)
- Wiring diagrams (the big circuits step by step too): [diagrams/](diagrams/), drawn by [../tools/draw_wiring.py](../tools/draw_wiring.py) (change a circuit in the script, then run `python Microbit/tools/draw_wiring.py` from the top folder). Pictures of how the ideas work: [ideas/](ideas/), drawn by [../tools/draw_ideas.py](../tools/draw_ideas.py)
- The micro:bit drivers (screen, robot, infrared) and the starter students open, still called `hackers.hex`: [drivers/](drivers/), the starter rebuilt by [../tools/code_tests/make_starter.js](../tools/code_tests/make_starter.js) after a driver changes.
- More screen ideas, for Week 2: [oled_sessions_notes.md](oled_sessions_notes.md), screen lessons first written for an earlier plan of the Python course, then dropped there (in MakeCode Python, not tested).
- Kuro's robot, shown as a demo in Blocks to Python: [his guide to it](robot/keyestudio_robot.md), and its demo programs in [robot/](robot/).
- **Parked: the rest of Python Hackers** (robots, remote control hacking, alarms, scams and secret codes): [python_hackers/](python_hackers/README.md). Not part of this course, but kept, with its code still tested.
- Planning status and to-dos: [PLAN.md](../../PLAN.md#microbit-2-microbit-to-pico)

## Who it's for
For students who've done [micro:bits: Blocks to Python](../1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md): they've typed MakeCode Python and MicroPython, worked in pairs, and clipped sensors and a light strip onto the pins. Some will have tried a breadboard in its More sections. Now everyone builds real circuits on one, then moves to a second small computer, and ends with a first look at C. (The club's other Python course, run by another teacher, is algorithms and data structures on Raspberry Pis: a different way on.)

**In pairs**, one kit box per pair. **The kit** ([BOM.md](BOM.md)) is bought before the course starts: a breadboard the micro:bit plugs into and a tiny screen for each pair, about £196 so far, with Week 5's part still to choose. The Picos are the club's own 10 kits.

## After this course
- **The club's Python course** (run by another teacher): algorithms and data structures, in Python on Raspberry Pis (small, cheap computers made in the UK for learning to code, used with a screen, keyboard and mouse).
- **A Pico of your own:** they cost a few pounds, plus a breadboard and a few parts.
