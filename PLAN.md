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
| [micro:bit 1: Blocks to Python](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md) | Restructured (12 December 2026) after the one-off micro:bit class (Class 5 of Scratch 2026-11): three weeks of Blocks, then three of Python, with a handout and short link per week. Code and tutorials not yet tested. Kit not bought | Russell reviews it, then order the [kit](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/BOM.md) |
| [Festive lights](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/christmas_lights.md) | Written as an at-home project; also the light strip in Weeks 3 and 6 | Buy one strip and test a short piece clipped to a micro:bit |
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
Written (12 December 2026): [README.md](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md) (for helpers), [students.md](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/students.md) and a handout per week ([week_1.md](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/week_1.md) to week_6.md, short links mb-btp-1 to mb-btp-6), the [cheat sheet](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/cheatsheet.md), [KIT.md](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/KIT.md) and a draft [BOM.md](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/BOM.md).

**Restructured after the one-off micro:bit class (12 December 2026, Class 5 of Scratch 2026-11).** Students loved it and sailed through a whole handout of tutorials in an hour, beginners too, so the old 6 weeks of Blocks were far too slow (see [learnings.md](Scratch%202026-11/learnings.md#microbits-class-5-12-december-they-loved-it-and-raced-through-it)). Decided that day, with the helpers:
- **The micro:bit courses are now three, all ending in Python:** 1. Blocks to Python (this one), 2. Python Inventors, 3. Python Robotics. The old Blocks course and old Blocks to Python are merged into this one; the old micro:bit Inventors (breadboard in Blocks) is gone, its kit and diagrams now Python Inventors'. Folders `N - Microbits - X`, titles "micro:bits: X". Short links `mb-btp-*` (this course) and `mb-inv-*` (Python Inventors); none of the old ones had been used in class.
- **Weeks 1 to 3 in Blocks:** a tour of the sensors, games, then radio with a fruit piano and light strip on crocodile clips. **Weeks 4 to 6 move to Python:** blocks are Python too; "why type?" (the same jobs both ways); then real MicroPython (speech, music, the strips, radio). It doesn't go deep: the club's Python course (algorithms and data structures, another teacher's) does that.
- **Kit, yes:** the Club Manager has agreed Russell can buy kit for the courses, so light strips and crocodile clips (and fruit) here, and the breadboard kit for Python Inventors. No no-kit versions of any lesson.
- **Pairs** in Weeks 3 and 5 (and some of 6): the paired Scratch class worked well, and radio needs two.
- **Week 1 demos:** the Techno:bit band and Russell's breadboard with the OLED and strips (they got students excited in the one-off class). Techno:bit also opens Week 4 and comes back in Week 6.
- **Standalone:** many of the first class will have done the one-off class, but it must also run for new students. Week 1 has a "Been here before?" jump.
- **No headphones** in this course's lessons: students get told to be quiet far too often.

To do, in this order:
- [ ] **Russell reviews the new course:** README, students page, all six handouts, KIT and BOM.
- [ ] **Test every code sample**, in MakeCode (flipping each to Blocks and back) and on a real V2, and Week 6's in https://python.microbit.org/. Especially (none tested yet):
  - Week 3: the fruit piano on pins 1 and 2, with GND on another fruit, playing through the V2's speaker. The light strip on pin 0 with the micro:bit's own sound on: does it flicker? (If so, add **set audio pin enabled false** to the handout.)
  - Week 4: the dice and name badge flip cleanly between Blocks and Python, and the bug-hunt bugs give the errors the handout says.
  - Week 5: every job done both ways, in MakeCode: the 8-ball (`answers[randint(0, len(answers) - 1)]`), the animation, find and replace (**Ctrl+H**: does MakeCode's Python editor have it?), the combo score, the loops and the list tune. Time it: is it enough for an hour, and not too much?
  - Week 6: `speech.say` and `speech.sing` on a V2 (loud enough?), `random.choice`, `music.play` with a list, the strip from MicroPython (`neopixel.NeoPixel(pin0, 8)`, values ≤ 40), `pin=None` keeping sound off the strip, and the radio code. Does **Send to micro:bit** work on the club's laptops?
  - **Week 6's "make your own techno track"** needs Techno:bit's single player and its tracker web page (GitHub Pages) ready before the course (Russell's doing both). Then: put the tracker page's real address in week_6.md, students.md and the course README (each has a **"link coming soon" placeholder** for now; search for `TODO: link to the tracker`), and check the handout's steps (make a track on the page, send it to the micro:bit from the page) match how the page works.
- [ ] **Russell checks every tutorial link** on week_1.md and week_2.md works in the simulator and on a V2. Done (13 December 2026): all 17 tutorials exist and need nothing we don't have; the Week 2 menu reordered (Rock Paper Scissors, the longest, moved to just before Crashy Bird) and Heads Guess described properly. Left out on purpose: button-mashing races (Tug-of-LED, Reaction Time), and anything needing headphones or a servo.
- [ ] Check the cupboard (list in [CUPBOARD.md](CUPBOARD.md)). Done (12 December 2026): **11 micro:bits**, all V2, each with a USB cable, battery pack and batteries. Still to count: crocodile clips.
  - Decided (12 December 2026): **buy 3 more micro:bits.** Safeguarding allows at most 12 students in a class, and we keep 2 spares (a helper's demo, and cover for one broken or taken home by accident): 14 in all. Three micro:bit V2 Go packs, £54, are on the [BOM](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/BOM.md).
- [x] Test every USB cable is a **data** cable: done (13 December 2026), all 11 are.
- [x] Order the kit ([BOM](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/BOM.md)): **ordered 13 December 2026**, about £125 from Kitronik and The Pi Hut. When it arrives: test one strip, then update [CUPBOARD.md](CUPBOARD.md).
- [x] **Saving work: no logins** (decided 13 December 2026). We won't ask students or families to sort out Microsoft or Google accounts (MakeCode has no accounts of its own), and nobody signs in on the club's laptops. Students carry on at home with a **Share** link: MakeCode shows the link and a **QR code**, so they scan it with a phone or copy the link onto paper. Written: [Microbit/saving.md](Microbit/saving.md) (both courses), a "Before you go" step on all 12 handouts, and the course README's [Saving work](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md#saving-work-no-logins). Still to try: **Share** works on the school's laptops.
- [ ] **Strips, decided 13 December 2026:** 7 whole strips, each cut to 8 lights at the end that already has a plug, because nobody sells short strips with wires on, and the pre-wired DFRobot strip clips are out of stock in the UK (and the bare clips are too fiddly). The Pi Hut's 1 m WS2812 strips sold out too, so it's **M5Stack's 50 cm SK6812 strips** (30 LEDs, a Grove-style plug at each end), with a **Grove to male jumper cable** plugged in for the crocodile clips. The leftover 22-light pieces are kept for later courses. Watch for the DFRobot clips coming back in stock ([The Pi Hut](https://thepihut.com/products/3-pin-led-strip-connector-cables-single-head-5-pieces): click **Notify me**).
- [ ] Helper prep: plug a Grove cable into the input end of each strip, cut 8 lights off that end, tape back the unused white wire, and bag a set per pair (see [KIT.md](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/KIT.md#helper-prep)).

## Festive lights (micro:bit NeoPixels)
Written: [christmas_lights.md](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/christmas_lights.md), an at-home project for students who get a micro:bit as a present. Also the light strip in Weeks 3 and 6 of Blocks to Python, on a short piece of strip clipped to the micro:bit.

To do:
- [ ] Test the blocks and the Python / MicroPython samples on a real WS2812 strip (our micro:bits are all V2).
- [ ] Test one 8-light piece, cut from the wired end of a strip: does the Grove cable fit its plug, are the colours yellow data, red power, black GND, do the crocodile clips grip the cable's pins, do the cut marks show through the coating, and does it run from the micro:bit's 3V at brightness 40 or less? Then check the in-class wiring in christmas_lights.md matches.
- [ ] Does a short piece need a resistor in the data line? christmas_lights.md says it's optional (330 Ω). Blocks to Python doesn't buy the resistor kit, so test a piece without one.
- [ ] Mention it to students in the last class before the holidays.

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
