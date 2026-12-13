# Planning status
What's still to do, course by course. Back to the [README](README.md).

Only future work goes here. Take things off once they're done (git history keeps the record).

## Focus: ready by the end of 2026
**[micro:bit 1: Blocks to Python](#microbit-1-blocks-to-python)** has to be ready to run by **31 December 2026**: a first full version is done (13 December), so refine it as ideas come, and test the code. Buy about £4 of fruit before Week 2.

**Scratch 2026-11, Class 6 (19 December):** students make a winter tune in the Techno:bit tracker alongside their Scratch scene ([handout](Scratch%202026-11/class_6_handout.md)). Before then:
- [ ] Try the tracker's **Send to micro:bit** and **Share…** on a school laptop (does a phone read the QR code off the school's screen, play the song, and send the link on?), and get the micro:bits, cables and battery packs out of the cupboard.

Parked until then: micro:bit 2 and 3, everything in [Other Courses](Other%20Courses/IDEAS.md), and the concepts.

## At a glance
| Course | Next step |
|---|---|
| [Intro Scratch Course](Intro%20Scratch%20Course/README.md) | Iterate when feedback comes in from the club |
| [micro:bit 1: Blocks to Python](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md) | Refine it as ideas come, test the code on a real V2; get ready when the kit arrives |
| [micro:bit 2: Python Inventors](Microbit/2%20-%20Microbits%20-%20Python%20Inventors/README.md) | Build each week's circuit on Kuro's 5609 with a test kit, then order the class kit (about £240) |
| [micro:bit 3: Python Robotics](Microbit/3%20-%20Microbits%20-%20Python%20Robotics/README.md) | Compare robot buggies and their prices |
| [Other Courses](Other%20Courses/IDEAS.md) | Pick one or two to plan properly |

## Intro Scratch Course
To do, when feedback comes in from the teachers, assistants and students who use it:
- [ ] Iterate on the guides, library and example course.
- [ ] **Find more lessons for the library:** look for good tutorials elsewhere (Scratch's own tutorials at https://scratch.mit.edu/ideas, and others), and recheck the Raspberry Pi catalogue for new **one screen** (`editor-`) projects.

## micro:bit 1: Blocks to Python
Start at the [course README](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md) (short link **mb-btp**). The kit's [BOM](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/BOM.md) is mb-btp-bom.

To do, in this order:
- [ ] **Refine it** as ideas come (first full version done 13 December 2026), starting at mb-btp.
- [ ] **Test on a real V2, now** (none tested yet):
  - **Least certain, so test these first:** does `range(4, -1, -1)` count backwards in MakeCode Python (Week 4's "Fill it up"; if not, change its hint)? What signal strengths does the treasure hunt really get on our floor (Week 6's levels)? Does a thick pencil line on paper set off pin 1 (Week 2's "What conducts?"; if not, take the pencil out of the handout and KIT)?
  - Week 3: the dice and name badge flip cleanly between Blocks and Python, and so do the six "guess the Python" programs (do they show `score += 1`, `global score`, `for index in range(4):` and `receivedNumber` in the `def` brackets, as the handout says?); the hungry pet (does deleting `global food` give a clear error, and what does `food = "3"` do?); the seven "Python first" challenges work in MakeCode Python (`for i in range(10):`, a `def` of your own called in three places, `input.running_time()` with `global start`, `randint`) and each flips back to Blocks; the bug-hunt bugs give the errors the handout says (a red squiggle you hover over); does Enter after a `:` indent the next line, and does Backspace come back out? On a school laptop, does the switch start as **Blocks | JavaScript**, and does it stay on Python after picking it from the arrow (even after a New Project, or the next Saturday)?
  - Week 4: every job both ways, including the 8-ball (`answers[randint(0, len(answers) - 1)]`, and is the Blocks one **set text list to array of** in Arrays?); what does `answers[3]` do on a 3-item list (an error, or something odd?); the `show_leds` frames, Job 2's icon names (`SMALL_DIAMOND`, `SURPRISED`), the combo score, and `IconNames.DUCK` in the loops; Job 8's debugging trick (`serial.write_value` and **Show data** under the simulator); the debugger as the handout describes it (the bug button under the simulator, clicking left of a line number for a red-dot breakpoint in Python, **Step over**, **Step into**, **Continue**, and does **Variables** show `x` in the loop and `roll` inside the dice's `def`?); Jobs 6 to 9 (does Ctrl+H rename cleanly, `range(1, 13)`, Job 8's two bugs show no squiggle, `led.toggle` and the **toggle** block's place in Led); the read-the-code answers (10; 0, 1, 2; fish; 10; 25); the seven challenges (joining strings with `+`, two lists with `for i in range(len(notes)):`, `led.unplot`, and does `range(4, -1, -1)` work in MakeCode Python?); does MakeCode's Python editor have find and replace (**Ctrl+H**)? Does it fill an hour, and not more?
  - Week 5: does the editor tour match python.microbit.org (Reference, Ideas and API on the left; the simulator's ▶ and sensor sliders on the right; dragging an example in; the dot popup)? `speech.say` and `speech.sing` (loud enough?); the real-Python one-liners (`Image.ALL_CLOCKS` and `ALL_ARROWS`, `Image("09990:...")` with `display.show(list, delay=300, loop=True)`, does `2 ** 100` scroll all 31 digits, `[::-1]` and `.upper()`, the dictionary with `random.choice(list(sounds))`); debugging and logging (does a runtime error scroll its line number; does `print` show in the simulator's **Serial** and in **Show serial** after sending; does `log` write **MY_DATA** with a table and graph, and does `log.delete()` clear it?); the six challenges (`str(temperature())`, the theremin's `music.pitch`, `microphone.sound_level()` on the strip, the story's `choose()`); `random.choice`, `music.play` with a list. Does **Send to micro:bit** work on the school's laptops, from python.microbit.org and from the [Techno:bit tracker](https://mtg101.github.io/Techno-bit/tracker/)? Try the techno steps on the handout end to end, on a real V2.
  - **Share** and its QR code on the school's laptops.
  - Week 6, the treasure hunt, on two or more V2s, on our floor: what signal strengths `radio.receive_full()` gives next to the beacon, across a room and a room or two away (does -100 to -46 suit the levels?), whether averaging 5 steadies it, and whether `power=1` makes it harder but still findable. Does building and testing leave enough time to hunt? Agree which rooms are ours. The tests section: does MicroPython's `assert` stop with an `AssertionError` and a line number on the micro:bit, and does `print("All tests passed")` show in serial? Kuro watches the two Khan Academy videos it links (Unit testing, Debugging with test cases) to check they suit our students. The challenges: does the body block the signal enough to tell direction, and does the beacon hear `"found"` between its beeps (sending and listening on one group)?
  - The 14 tutorials on Week 1, in the simulator and on a V2.
- [ ] **When the kit arrives:**
  - Update [CUPBOARD.md](CUPBOARD.md): 14 micro:bits, the strips, cables and crocodile leads.
  - Test one strip before cutting all 7: does the Grove cable fit, are the colours yellow data, red power, black GND, do the crocodile clips grip its pins, do the cut marks show through the coating, does 8 lights run from the micro:bit's 3V at brightness 40 or less? Does it need a 330 Ω resistor in the data line (we haven't bought one)?
  - Week 2: sound on crocodile clips (pin 0 to the plug's tip, GND to the part nearest the cable): with Kuro's speaker (on its aux lead), and with one of the club's headsets (is GND the next part along on those, and how loud is it?). Check the club's headsets have a headphone jack.
  - Week 2: the fruit piano (banana on pin 1, easy peeler on pin 2, easy peeler on GND). Do the clips hold when they bite the peel, or do they slip off? And the "More with clips/radio" extras: does a human chain of 4 still play, does a pencil line trigger pin 1, and does the tilt-steering (map, round, set pixel color) work? Does the strip flicker when the micro:bit makes a sound? (If so, add **set audio pin enabled false** to the handout.)
  - The strip code: Weeks 2 and 5 (`neopixel.NeoPixel(pin0, 8)`, `pin=None`), and the light strip guide's blocks and Python.
  - Helper prep: plug a Grove cable into each strip's input end, cut 8 lights off, tape back the unused white wire, bag 7 sets (see [KIT.md](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/KIT.md#helper-prep)).
- [ ] Near the end of the course: point students who get a micro:bit at the [light strip guide](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/christmas_lights.md) for an at-home project.
- [ ] **Later, for another course:** when the pre-wired DFRobot strip clips are back in stock in the UK (click **Notify me** at [The Pi Hut](https://thepihut.com/products/3-pin-led-strip-connector-cables-single-head-5-pieces)), buy some for the leftover 22-light strip pieces.

## micro:bit 2: Python Inventors
Start at the [course README](Microbit/2%20-%20Microbits%20-%20Python%20Inventors/README.md) (short links mb-inv-1 to mb-inv-6) and the draft [BOM](Microbit/2%20-%20Microbits%20-%20Python%20Inventors/BOM.md).

To do:
- [ ] **Kuro reviews the replan**, especially the new Weeks 5 and 6. Pre-improved on 13 December 2026 with what we learned refining Blocks to Python: every week has seven challenges getting harder plus seven more to try (own sensors, radio with another pair), debugging ("circuit or code?", `serial.write_value` graphs), testing (a ruler test in Week 3, test tables in Weeks 5 and 6), consistent headings, and a fuller helper guide and student page.
- [ ] **Buy one of each exact part on the [BOM](Microbit/2%20-%20Microbits%20-%20Python%20Inventors/BOM.md)** (a test kit) before ordering for the class. Kuro's starter-pack parts are close, but not the ones we'd buy: legs, sizes, pin orders and brightness differ between makers, and the handouts and diagrams have to match what's in the students' boxes. That's the LEDs (red, yellow, green and the RGB LED), resistor kit, tall buttons, knob, distance sensor, screen and breadboard wire kit. The 5609 is Kuro's own already.
- [ ] **Build every week's circuit on Kuro's 5609 and run its code,** in the simulator and for real, **with the test kit's parts**. Fix the handouts and diagrams to match what really works:
  - Week 1: does `pins.set_pull` on pin 8 with a button to 0V read 0 when pressed? Does the tall button fit across the gap (e20, f20, e22, f22)? Does `pins.set_audio_pin_enabled(False)` stop the red LED flickering when it beeps?
  - Week 2: the knob's leg spacing (the diagram has f19, f21, f23). The RGB LED: its leg order (the diagram has red, −, green, blue), analog write on pins 13, 14 and 15 all at once, and whether the white looks white with three 220 Ω resistors.
  - Week 3: the distance sensor. Buy one Adafruit RCWL-1601 (The Pi Hut, only 8 left on 9 December 2026; DigiKey UK has plenty): does it work at the micro:bit's 3 V, from USB **and** on batteries? Do its pins come fitted? Do its size and pin order match the diagram? Does the **sonar** extension read it on pins 1 and 2?
  - Week 4: **one OLED screen** with hammer headers on pins 19 and 20: does the **SSD1306_OLED** extension work with it, in Python? How long does wiring take? The screen's pin order. Questions also in the [OLED notes](Microbit/2%20-%20Microbits%20-%20Python%20Inventors/oled_sessions_notes.md).
  - Check the names: `AnalogPin` for pins 13 to 15, `sonar.ping`, the `OLED` names, `//` and `str()`.
  - Debugging: does `serial.write_value` draw a graph under **Show data**, for the simulator and for a real micro:bit (**Device**, over the cable), and can that run while MakeCode downloads? In MakeCode Python, do `abs()`, `max()`, `min()` on a list, and a list of `DigitalPin`s in a `for` loop (the Week 1 chase) all work? Try a few challenges and **More to try** items from each week end to end (`input.on_sound`, `input.acceleration`, `input.sound_level()` and radio alongside the extensions).
- [ ] **Week 4's Game of Life (new, untested):** run it on a real screen. Is it fast enough? (Does the OLED extension send every square to the screen one at a time? If it's slow, try fewer squares or a shorter pause.) Does `OLED.draw_rectangle` take two corners, as the code assumes? Do MakeCode Python's `cells: List[number] = []`, `global` on a list, and a function returning `count` all work? Try the 5 × 5 version in the simulator too. Then the Week 6 Life machine (knob, button, beep when it all dies).
- [ ] **Week 5 (new, untested):** do the pins of the strip's Grove cable push into the breadboard and stay put, and does the wiring in [the diagram](Microbit/2%20-%20Microbits%20-%20Python%20Inventors/diagrams/strip_distance.png) work (the strip and distance sensor both on 3V)? Do the **neopixel** and **sonar** extensions work together in Python? Does `sonar.ping` give 0 with no echo (the handout says so)? Does `range` with a negative number do nothing? `input.on_logo_event`, `global`, a function with `return` and nothing after it, and string `==` in MakeCode Python. Does the siren flicker the strip?
- [ ] **Week 6 (new, untested):** the pin table, especially the distance sensor moved to pins 12 and 16, and all three extensions in one project. Try two or three of the gadget ideas end to end, to check they fit an hour.
- [ ] Time each week: Week 1 has the breadboard intro, blink, traffic lights and a crossing; is that too much?
- [ ] **Add a PIR motion sensor?** A PIR spots people moving, which the micro:bit can't. It needs no extension: it's a plain digital read on one pin. Find one that runs at 3 V with its pins already fitted (the small AM312 runs at 3 V; the common HC-SR501 wants 5 V). Buy one to try on the 5609, then decide where it goes, add it to the BOM, and draw its wiring.
- [ ] **Idea, for when we plan it: how sound works, with headphones and different speakers.** A couple of USB speakers, a couple of other kinds (a plain speaker, a piezo buzzer) and some headphones, so students try each one on the micro:bit's pins and see how they differ: which needs its own power, which is loud, which only beeps. It bends the "something new, not a part the micro:bit already has" rule (the micro:bit has a speaker), but the point is comparing how they work. Check what's safe to wire straight to a pin first.
- [ ] Then finalise the BOM and order the kit.

## micro:bit 3: Python Robotics
A placeholder ([README.md](Microbit/3%20-%20Microbits%20-%20Python%20Robotics/README.md)), so every micro:bit idea is listed. Nothing's written until we've picked a robot.

To do (not before Blocks to Python is done):
- [ ] Compare robot buggies (Kitronik :MOVE Motor, 4tronix Bit:Bot, DFRobot Maqueen, Elecfreaks Cutebot): price per robot and per class, sensors, batteries, toughness, Python support.
- [ ] Take the numbers to the Club Manager about funding. Not discussed yet: the kit agreement covers the first two micro:bit courses, not robots. One robot for a whole-class project might be an easy first ask.

## Other Courses
Ideas only, in [IDEAS.md](Other%20Courses/IDEAS.md).

- **[Vibe Coding and Proper Development](Other%20Courses/IDEAS.md#vibe-coding-and-proper-development):
- **8-Bit Retro Coding:** pick one machine (Spectrum or C64) when it's planned.
- **Concepts**, not yet courses: [Science Ninja Team Gatchaman](Other%20Courses/Science%20Ninja%20Team%20Gatchaman/CONCEPT.md) (group projects for kids the standard lessons don't grab) and [Butlerian Jihad](Other%20Courses/Butlerian%20Jihad/CONCEPT.md) (offline / mesh-network sessions).
- **Butlerian Jihad classes:** two drop-in classes for when the internet's down and class is still on, in [classes.md](Other%20Courses/Butlerian%20Jihad/classes.md). Get ready before it happens:

## All courses
- **Kuro reviews every course Claude helped write, before it runs:** read each page as a student and as a helper, check it follows [learnings.md](Scratch%202026-11/learnings.md) and the conventions in [CLAUDE.md](CLAUDE.md), and try the code and tutorials for real. Still to review: micro:bit 1 (Blocks to Python: the shape of the classes is agreed, 13 December 2026, but the code and tutorials still need trying for real), micro:bit 2 (Python Inventors), and each new course as it's written.
