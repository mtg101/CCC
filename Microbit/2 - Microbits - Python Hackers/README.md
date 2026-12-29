# micro:bits: Python Hackers
![Under construction](../under_construction.svg)

**Short link to this page: [mtg101.github.io/CCC/mb-hack](https://mtg101.github.io/CCC/mb-hack)** ([TV version](https://mtg101.github.io/CCC/mb-hack/tv))

> **On hold (decided 29 December 2026):** Blocks to Python runs at least twice before the club considers a follow-on course, and this one probably needs a bigger rethink first: robots, breadboards and screens for a whole class are expensive. Until then nothing more is bought for it, and its kit that Kuro already has (his robot, the breadboard with a screen, the test kit) is shown as demos in Blocks to Python, with advanced students trying it.
>
> **Work in progress.** Reshaped on 13 December 2026, moved to MicroPython on 19 December 2026, and robots folded in on 21 December 2026: not yet tried in class. Every program runs in python.microbit.org's simulator (the code tests), but none of the circuits or drivers has been tried on real parts yet (see [PLAN.md](../../PLAN.md)).

A 6-week course after [micro:bits: Blocks to Python](../1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md), in **Python**, on a breadboard, with the **BBC micro:bit** (BBC as in the British Broadcasting Corporation: [why](../README.md#why-bbc)). Hackers in the good sense:
- **Exploring:** understanding how stuff really works is cool. How does a robot follow a road? How does an alarm know you're there? What does a remote control say? Then making hardware do cool things it wasn't built for.
- **White hats:** breaking in **with permission**, to find the holes and fix them before the crooks do. The one rule: **only ever break into your own things, or ones you've been asked to test.** Breaking into anyone else's lock, computer or messages is a crime, even "just to see".

Weeks 1 and 2 build circuits and a screen. Weeks 3 and 4 code a robot, one per pair (7 for the club, a spare included; 4, two pairs to each, is the cheaper option). Weeks 5 and 6 are how remotes, radios, alarms and codes get hacked, and how to stop it, and how to spot a scam.

## The six weeks
| Week | Handout (web page) | Start here | Then | New Python ideas |
|---|---|---|---|---|
| 1 | [**Lights, Buttons and Knobs**](https://mtg101.github.io/CCC/mb-hack-1) ([Markdown](week_1.md)) | Blink an LED in Python | A knob mixing colours on an RGB LED, traffic lights with a function, then the big project: a pedestrian crossing | Pins in Python, `def` with inputs, `if`, 0 to 1023; debugging: circuit or code? |
| 2 | [**A Screen of Your Own**](https://mtg101.github.io/CCC/mb-hack-2) ([Markdown](week_2.md)) | "Hello!" on the screen | Words and numbers, and what a driver is; the big project: a four-button game controller and an Etch-a-Sketch, tilt to draw | Drivers and `import`, clear, draw and show, strings and numbers, x and y |
| 3 | [**Robots: Make It Move**](https://mtg101.github.io/CCC/mb-hack-3) ([Markdown](week_3.md)) | Press A: the robot drives for a second | Forward, back and turns as functions, a square and a dance; the big project: a robot pet that stops before walls and comes to your hand (its distance sensor measures with an echo) | Functions you make, `for` loops, speeds and timing, `if`/`elif`/`else` on a distance |
| 4 | [**Robots: Follow the Road**](https://mtg101.github.io/CCC/mb-hack-4) ([Markdown](week_4.md)) | See what the line sensors see | Follow a road drawn on paper; the big project: a self-driving car that follows the road, stops for things in front, and shows it with its lights | Reading two sensors, `and`, remembering what happened last, a test table |
| 5 | [**Remote Control Hacking**](https://mtg101.github.io/CCC/mb-hack-5) ([Markdown](week_5.md)) | Read a remote's codes | A light strip's remote controls your micro:bit, an infrared LED makes the micro:bit its remote, record and replay its buttons, then hijack another pair's robot by radio, and stop it with a rolling code; hack the classroom TV all together | Hexadecimal, `None`, a list of times, a replay attack, a rolling counter |
| 6 | [**Alarms, Scams and Secret Codes**](https://mtg101.github.io/CCC/mb-hack-6) ([Markdown](week_6.md)) | A safe with a code on **A** and **B** | Crack your partner's safe; the big project: a burglar alarm (a motion sensor and a door sensor, armed with a code), then fool its sensors, secret messages and cracking them, and spot the phish | Strings and `len()`, brute force, modes, `ord()`, `chr()` and `%` |

Each title opens the handout as a web page, as students see it in class (add `/tv` for the classroom TV, like [mb-hack-1/tv](https://mtg101.github.io/CCC/mb-hack-1/tv)). Edit the Markdown: the web pages are built from it (see [SHORT_LINKS.md](../../SHORT_LINKS.md)).

## For students: how every class works
Each week has its own page, in the table above: open this week's one in class (an assistant will show its short link on the TV).

1. **Start here:** build this week's first circuit and type its code as soon as you sit down. It's on this week's page.
2. **Today:** a warm up, then the week's **big project**, in order. Each step opens its own page, and builds on the last. Under each step, **Talk about** is something to talk over with your partner before you move on: it's how you find out why it matters.
3. **Change it, then More:** when it works, change the *code* to make it do something different. Then try the week's More page: challenges, getting harder as you go down, and more than anyone can finish.
4. **Try it in the simulator** on the right of the editor first, then **Send to micro:bit**.

### Working in pairs
Every week. In Weeks 3 and 4 your pair has its own robot.
1. **Agree the plan and the test:** "we'll wire the knob to pin 1, and test it by turning it and watching the colour change".
2. **One of you builds, the other types.** Then swap for the next step.
3. **Stuck?** Talk to each other first, then ask an assistant together.

## Python tips
- **Spaces at the start of a line matter.** Everything inside a `def`, `if` or `for` is pushed in by the same amount. The editor does it for you when you press Enter after a `:`.
- **Type a dot** after `pin0`, `oled` or `radio`, and a list of everything it can do pops up.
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
- **A robot of your own:** the one we use is the [Keyestudio Smart Robot Car (KS4036F)](https://www.amazon.co.uk/dp/B0BY43BB3F), about £28 (December 2026), plus 3 AAA batteries. Put [our robot driver](drivers/robot.py) in a project (it's in [the starter](drivers/hackers.hex)) and the Week 3 and 4 code runs on it.
- **Staying safe:** [scams, tricks and a family password](staying_safe.md) (**mtg101.github.io/CCC/mb-hack-safe**): the tricks crooks use on people, online and off, how to spot them, who to tell, and how to set up a family password. Read it with your family.

## Links
- **Assistant's guide** (how each class runs, helping with circuits and Python, before the course, week by week): [assistant_guide.md](assistant_guide.md)
- For students and families, on this page (share its short link): [how every class works](#for-students-how-every-class-works), [Python tips](#python-tips), [breadboard tips](#breadboard-tips) and [keep going at home](#keep-going-at-home)
- **Taking code home** (no logins): our **take-your-code-home page**, [mtg101.github.io/CCC/code](https://mtg101.github.io/CCC/code): paste the code in and scan its QR code with a phone (nothing uploaded); at home it says to start from the course's starter, for the drivers. Step by step: [Keeping your projects](../saving.md#the-microbit-python-editor-pythonmicrobitorg-take-your-code-home).
- Staying safe, for students and their families (scams, a family password, where to get help): [staying_safe.md](staying_safe.md), short link **mb-hack-safe**
- Kit list: [KIT.md](KIT.md) · Shopping list (draft): [BOM.md](BOM.md) · Trying the test kit: [device_tests.md](device_tests.md) · What Kuro's bought so far: [PURCHASES.md](PURCHASES.md) · Ideas for extras: [IDEAS.md](IDEAS.md)
- Wiring diagrams (the big circuits step by step too): [diagrams/](diagrams/), drawn by [../tools/draw_wiring.py](../tools/draw_wiring.py) (change a circuit in the script, then run `python Microbit/tools/draw_wiring.py` from the top folder). Pictures of how the ideas work (an echo, steering a robot, a replay attack, Alice, Bob and Eve): [ideas/](ideas/), drawn by [../tools/draw_ideas.py](../tools/draw_ideas.py)
- The drivers (screen, robot, infrared) and the starter students open: [drivers/](drivers/), the starter rebuilt by [../tools/code_tests/make_starter.js](../tools/code_tests/make_starter.js) after a driver changes.
- More screen ideas, for Week 2: [oled_sessions_notes.md](oled_sessions_notes.md), screen lessons first written for an earlier plan of the Python course, then dropped there (in MakeCode Python, from before this course moved to MicroPython).
- Planning status and to-dos: [PLAN.md](../../PLAN.md)

## Who it's for
For students who've done [micro:bits: Blocks to Python](../1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md): they've typed MakeCode Python and MicroPython, worked in pairs, and clipped sensors and a light strip onto the pins. Now they build real circuits on a breadboard: screens, game controllers, infrared, motion sensors, things the micro:bit doesn't already have; code a robot; and use them to learn how security works, from both sides. (The club's other Python course, run by another teacher, is algorithms and data structures on Raspberry Pis (small, cheap computers made in the UK for learning to code, used with a screen, keyboard and mouse): a different way on.)

**In pairs**, one kit box per pair, and a robot per pair in Weeks 3 and 4. **The kit** ([BOM.md](BOM.md)) is bought before the course starts. Coded in **MicroPython** all six weeks, in the same editor Blocks to Python ends with (https://python.microbit.org/), with the course's own drivers for the screen, the robot and infrared in [a starter project](drivers/hackers.hex) (see the [assistant's guide](assistant_guide.md#which-python)).

## After this course
- **The club's Python course** (run by another teacher): algorithms and data structures, in Python on Raspberry Pis (small, cheap computers made in the UK for learning to code, used with a screen, keyboard and mouse). The MicroPython from this course works the same there.
- **[Raspberry Pi Pico Electronics](../../Other%20Courses/IDEAS.md#raspberry-pi-pico-electronics)** (an idea): a different small computer, programmed in MicroPython, like this course.
