# Planning status
Where each course's planning has got to, and what's still to do. Back to the [README](README.md).

Update this when something moves on. Take things off once they're done (git history keeps the record).

## Focus: done by the end of 2026
This has to be ready to run by **31 December 2026**. Everything else is on hold until it is.

- **[micro:bit 1: Blocks to Python](#microbit-1-blocks-to-python)**: Russell reviews the new plan and handouts, then test the code. **Kit ordered 13 December 2026** (about £125: 3 more micro:bits, 7 light strips with Grove cables, crocodile leads; see the [BOM](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/BOM.md)). Plus about £4 of fruit before Week 3.

Done: the first pass of the [Intro Scratch Course](#intro-scratch-course) (December 2026).

Parked until then: micro:bit 2 and 3, everything in [Other Courses](Other%20Courses/IDEAS.md), and the concepts.

## At a glance
| Course | Status | Next step |
|---|---|---|
| [Scratch 2026-11](Scratch%202026-11/README.md) | Ran in November 2026 | Done. Its [learnings](Scratch%202026-11/learnings.md) feed every other course. |
| [Intro Scratch Course](Intro%20Scratch%20Course/README.md) | First pass done (December 2026): guides, 19-lesson library, example course | Iterate when feedback comes in from the club |
| [micro:bit 1: Blocks to Python](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md) | Written: three weeks of Blocks, then three of Python, a handout and short link per week. Kit ordered (13 December 2026). Code not yet tested | Russell reviews it, then test the code on a real V2 |
| [micro:bit 2: Python Inventors](Microbit/2%20-%20Microbits%20-%20Python%20Inventors/README.md) | Replanned first draft (12 December 2026): 6 weeks of breadboard circuits in MakeCode Python, ending with an alarm and an invent-your-own gadget, with a handout and short link per week. Kit about £240 | Build each week's circuit on Russell's 5609 with a test kit (see its to-dos) |
| [micro:bit 3: Python Robotics](Microbit/3%20-%20Microbits%20-%20Python%20Robotics/README.md) | Placeholder only | Compare robot buggies and their prices |
| [Other Courses](Other%20Courses/IDEAS.md) | Ideas only | Pick one or two to plan properly |

## Intro Scratch Course
Written: [README.md](Intro%20Scratch%20Course/README.md) (start here), [teacher_guide.md](Intro%20Scratch%20Course/teacher_guide.md), [assistant_guide.md](Intro%20Scratch%20Course/assistant_guide.md), the [lesson library](Intro%20Scratch%20Course/library.md), the [example course](Intro%20Scratch%20Course/example_course.md) and [handout.md](Intro%20Scratch%20Course/handout.md) (student handout for the example course).

Different teachers will run this, so teachers can pick any 6 lessons from the library, or use the example course.

**First pass done (December 2026).** I'll come back and iterate on it when I get feedback from the club: from teachers and assistants who run it, and from the students. The open items below can wait until then.

To do:
- [ ] **Find more lessons for the library:** look for good tutorials elsewhere (Scratch's own tutorials at https://scratch.mit.edu/ideas, and others), and recheck the Raspberry Pi catalogue for new **one screen** (`editor-`) projects.

## micro:bit 1: Blocks to Python
**Written, and the kit's ordered.** Start at the [course README](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md) (short link **mb-btp**): six handouts (mb-btp-1 to mb-btp-6), the student page, the cheat sheet, KIT, the [BOM](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/BOM.md) (**mb-btp-bom**: about £125, ordered 13 December 2026) and the [light strip guide](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/christmas_lights.md) (Weeks 3 and 6, and an at-home project).

Decided (the reasons are in the README, the BOM and git history):
- Three weeks of Blocks, then three of Python, ending in MicroPython. Pairs in Weeks 3 and 5 (and some of 6). Rebuilt on 12 December 2026 after the [one-off micro:bit class](Scratch%202026-11/learnings.md#microbits-class-5-12-december-they-loved-it-and-raced-through-it) showed the old Blocks course was far too slow.
- Kit gets bought: no no-kit versions. No headphones. No logins: students carry on at home with a MakeCode **Share** link or QR code ([saving.md](Microbit/saving.md)).
- Light strips: 7 M5Stack 50 cm strips, 8 lights cut from the plug end, a Grove cable for the crocodile clips. The leftover 22-light pieces wait for pre-wired DFRobot strip clips (out of stock in the UK: click **Notify me** at [The Pi Hut](https://thepihut.com/products/3-pin-led-strip-connector-cables-single-head-5-pieces)).
- Week 6's creative slot: make your own techno track on the Techno:bit tracker page.

To do, in this order:
- [ ] **Russell reviews the course**, starting at mb-btp.
- [ ] **Test on a real V2, now** (none tested yet):
  - Week 4: the dice and name badge flip cleanly between Blocks and Python; the bug-hunt bugs give the errors the handout says.
  - Week 5: every job both ways, including the 8-ball (`answers[randint(0, len(answers) - 1)]`); does MakeCode's Python editor have find and replace (**Ctrl+H**)? Does it fill an hour, and not more?
  - Week 6: `speech.say` and `speech.sing` (loud enough?), `random.choice`, `music.play` with a list, the radio code. Does **Send to micro:bit** work on the school's laptops?
  - **Share** and its QR code on the school's laptops.
  - The 17 tutorials on Weeks 1 and 2, in the simulator and on a V2 (all checked to exist, 13 December 2026).
- [ ] **When the kit arrives:**
  - Update [CUPBOARD.md](CUPBOARD.md): 14 micro:bits, the strips, cables and crocodile leads.
  - Test one strip before cutting all 7: does the Grove cable fit, are the colours yellow data, red power, black GND, do the crocodile clips grip its pins, do the cut marks show through the coating, does 8 lights run from the micro:bit's 3V at brightness 40 or less? Does it need a 330 Ω resistor in the data line (we haven't bought one)?
  - Week 3: the fruit piano (banana on pin 1, easy peeler on pin 2, easy peeler on GND). Does the strip flicker when the micro:bit makes a sound? (If so, add **set audio pin enabled false** to the handout.)
  - The strip code: Weeks 3 and 6 (`neopixel.NeoPixel(pin0, 8)`, `pin=None`), and the light strip guide's blocks and Python.
  - Helper prep: plug a Grove cable into each strip's input end, cut 8 lights off, tape back the unused white wire, bag 7 sets (see [KIT.md](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/KIT.md#helper-prep)).
- [ ] **When the Techno:bit tracker is published:** put its address in week_6.md, students.md and the course README (search for `TODO: link to the tracker`), and check Week 6's steps (make a track on the page, send it to the micro:bit from the page) match how the page works.
- [ ] Near the end of the course: point students who get a micro:bit at the [light strip guide](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/christmas_lights.md) for an at-home project.

## micro:bit 2: Python Inventors
Written (first draft, 9 December 2026; replanned 12 December 2026): [README.md](Microbit/2%20-%20Microbits%20-%20Python%20Inventors/README.md) (for helpers), the [student page](Microbit/2%20-%20Microbits%20-%20Python%20Inventors/students.md) with one handout a week ([week_1.md](Microbit/2%20-%20Microbits%20-%20Python%20Inventors/week_1.md) to [week_6.md](Microbit/2%20-%20Microbits%20-%20Python%20Inventors/week_6.md), short links `mb-inv-1` to `mb-inv-6`), [KIT.md](Microbit/2%20-%20Microbits%20-%20Python%20Inventors/KIT.md), the draft [BOM.md](Microbit/2%20-%20Microbits%20-%20Python%20Inventors/BOM.md), the wiring diagrams (drawn by [draw_wiring.py](Microbit/tools/draw_wiring.py)) and the [OLED notes](Microbit/2%20-%20Microbits%20-%20Python%20Inventors/oled_sessions_notes.md) it grew from.

After Blocks to Python: real circuits on a breadboard, coded in **MakeCode Python** all six weeks (the simulator, and the sonar, OLED and neopixel extensions).

**Replanned (12 December 2026)** so it doesn't repeat Blocks to Python, which now does radio and MicroPython: Weeks 1 to 4 kept (traffic lights and a button, knob and RGB LED, distance sensor, screen); Week 5 is new, **Alarm!** (the distance sensor as a tripwire, a light strip from Blocks to Python on the breadboard, modes and a secret code); Week 6 is new, **Invent a Gadget** (each pair plans and builds their own from the parts so far). The old radio and MicroPython weeks are gone. The kit is about £240 for a class in pairs (agreed: we buy it). Every part is something the micro:bit doesn't already have, and no "press as fast as you can" games.

To do:
- [ ] **Russell reviews the replan**, especially the new Weeks 5 and 6, and whether Weeks 1 to 4 need more in them for fast students.
- [ ] **Buy one of each exact part on the [BOM](Microbit/2%20-%20Microbits%20-%20Python%20Inventors/BOM.md)** (a test kit) before ordering for the class. Russell's starter-pack parts are close, but not the ones we'd buy: legs, sizes, pin orders and brightness differ between makers, and the handouts and diagrams have to match what's in the students' boxes. That's the LEDs (red, yellow, green and the RGB LED), resistor kit, tall buttons, knob, distance sensor, screen, hammer headers and breadboard wire kit. The 5609 is Russell's own already.
- [ ] **Build every week's circuit on Russell's 5609 and run its code,** in the simulator and for real, **with the test kit's parts**. Fix the handouts and diagrams to match what really works:
  - Week 1: does `pins.set_pull` on pin 8 with a button to 0V read 0 when pressed? Does the tall button fit across the gap (e20, f20, e22, f22)? Does `pins.set_audio_pin_enabled(False)` stop the red LED flickering when it beeps?
  - Week 2: the knob's leg spacing (the diagram has f19, f21, f23). The RGB LED: its leg order (the diagram has red, −, green, blue), analog write on pins 13, 14 and 15 all at once, and whether the white looks white with three 220 Ω resistors.
  - Week 3: the distance sensor. Buy one Adafruit RCWL-1601 (The Pi Hut, only 8 left on 9 December 2026; DigiKey UK has plenty): does it work at the micro:bit's 3 V, from USB **and** on batteries? Do its pins come fitted? Do its size and pin order match the diagram? Does the **sonar** extension read it on pins 1 and 2?
  - Week 4: **one OLED screen** with hammer headers on pins 19 and 20: does the **SSD1306_OLED** extension work with it, in Python? How long does wiring take? The screen's pin order. Questions also in the [OLED notes](Microbit/2%20-%20Microbits%20-%20Python%20Inventors/oled_sessions_notes.md).
  - Check the names: `AnalogPin` for pins 13 to 15, `sonar.ping`, the `OLED` names, `//` and `str()`.
- [ ] Check the hammer headers fit the 5609's pin 19 and 20 holes, and how many boards one header does.
- [ ] **Week 5 (new, untested):** do the pins of the strip's Grove cable push into the breadboard and stay put, and does the wiring in [the diagram](Microbit/2%20-%20Microbits%20-%20Python%20Inventors/diagrams/strip_distance.png) work (the strip and distance sensor both on 3V)? Do the **neopixel** and **sonar** extensions work together in Python? Does `sonar.ping` give 0 with no echo (the handout says so)? Does `range` with a negative number do nothing? `input.on_logo_event`, `global`, a function with `return` and nothing after it, and string `==` in MakeCode Python. Does the siren flicker the strip?
- [ ] **Week 6 (new, untested):** the pin table, especially the distance sensor moved to pins 12 and 16, and all three extensions in one project. Try two or three of the gadget ideas end to end, to check they fit an hour.
- [ ] Time each week: Week 1 has the breadboard intro, blink, traffic lights and a crossing; is that too much?
- [ ] **Add a PIR motion sensor?** (Looked at MakeCode's extension list for more cheap parts, 12 December 2026.) A PIR spots people moving, which the micro:bit can't. It needs no extension: it's a plain digital read on one pin. Find one that runs at 3 V with its pins already fitted (the small AM312 runs at 3 V; the common HC-SR501 wants 5 V). Buy one to try on the 5609, then decide where it goes, add it to the BOM, and draw its wiring.
  - Decided against (12 December 2026): **servos** (they can draw more power than the micro:bit gives, so it restarts) and **4-digit number displays** (the OLED screen already shows numbers).
- [ ] Then finalise the BOM and order the kit.

## micro:bit 3: Python Robotics
A placeholder ([README.md](Microbit/3%20-%20Microbits%20-%20Python%20Robotics/README.md)), so every micro:bit idea is listed. Nothing's written until we've picked a robot.

To do (not before Blocks to Python is done):
- [ ] Compare robot buggies (Kitronik :MOVE Motor, 4tronix Bit:Bot, DFRobot Maqueen, Elecfreaks Cutebot): price per robot and per class, sensors, batteries, toughness, Python support.
- [ ] Take the numbers to the Club Manager about funding. Not discussed yet (12 December 2026): the kit agreement covers the first two micro:bit courses, not robots. One robot for a whole-class project might be an easy first ask.

## Other Courses
Ideas only, in [IDEAS.md](Other%20Courses/IDEAS.md).

- **Vibe Coding, Proper Development, and Vibe Coding for Proper Development:** now three separate ideas. Vibe Coding is a game each; Proper Development is no AI, changing a ready-made game by hand; the combined one is a shared class game with pull requests, branches between classes and teacher-only merge. Before planning:
  - [ ] Pick which of the three to run first.
  - [ ] Find an AI coding tool that's OK for the age group (most need accounts and are 13+), or settle on the "helper drives the AI on the big screen" format.
  - [ ] Safeguarding sign-off.
  - [ ] Pick a source control option kids can use without a command line.
  - [ ] **Timed dry run:** build the six weeks' games at home with the actual tool and model, and time each change. Most need to come back in under ~2 minutes to fit a 1-hour class (see "Will it fit in an hour?" in [IDEAS.md](Other%20Courses/IDEAS.md#vibe-coding-making-things-with-ai)).
- **8-Bit Retro Coding:** pick one machine (Spectrum or C64) when it's planned.
- [ ] Pick one or two ideas to plan properly. IDEAS.md suggests Make Music with Code and 8-Bit Retro first.
- **Concepts**, not yet courses: [Science Ninja Team Gatchaman](Other%20Courses/Science%20Ninja%20Team%20Gatchaman/CONCEPT.md) (group projects for kids the standard lessons don't grab) and [Butlerian Jihad](Other%20Courses/Butlerian%20Jihad/CONCEPT.md) (offline / mesh-network sessions).
- **Butlerian Jihad classes:** two drop-in classes for when the internet's down and class is still on, in [classes.md](Other%20Courses/Butlerian%20Jihad/classes.md). Get ready before it happens:
  - [ ] Pack the kit box, and print the page, the register, the "next time" sheet, cipher wheels and a Morse chart.
  - [ ] Ask the Club Manager to tell families class still runs when the internet's down, and to keep a printed list of emergency contacts and allergies.
  - [ ] Agree with the school: the camp stove indoors, and what happens if the building's closed.
  - [ ] Flash micro:bits with a radio messenger, and install MakeCode's offline app on the teacher's laptop.

## All courses
- [ ] **Buy 2 or 3 USB-C laptop chargers** for the club (see [CUPBOARD.md](CUPBOARD.md#to-buy-for-the-club)): a laptop that runs low in class can't go back in the school's charging trolley. Every course's laptop set-up now says to check the batteries and put the chargers out.
- [ ] **Russell reviews every course Claude helped write, before it runs:** read each page as a student and as a helper, check it follows [learnings.md](Scratch%202026-11/learnings.md) and the conventions in [CLAUDE.md](CLAUDE.md), and try the code and tutorials for real. Still to review: micro:bit 1 (Blocks to Python, restructured), micro:bit 2 (Python Inventors), and each new course as it's written.
- **Handouts as real web pages: yes (decided 12 December 2026,** changing the "not for now" of 9 December). In the one-off micro:bit class (Class 5 of Scratch 2026-11), clicking a tutorial on a handout's GitHub page took students away from their list of tutorials, and Markdown on GitHub can't open links in a new tab. So the short links now show each handout as a web page, built from the Markdown by the short-links workflow: every link opens in a new tab, and leaving the page asks "are you sure?". The Markdown is still what we edit (see [SHORT_LINKS.md](SHORT_LINKS.md)).
