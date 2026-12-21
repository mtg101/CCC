# Testing on real parts: micro:bits: Python Hackers
Back to the [course summary](README.md). What to try with the **test kit** (one of each exact part on the [BOM](BOM.md#the-test-kit-one-of-each-first), about £85 plus postage) before ordering for the class: legs, sizes, pin orders and brightness differ between makers, and the handouts and diagrams have to match what's in the students' boxes. Fix the handouts and diagrams to match what really works. The to-dos are in [PLAN](../../PLAN.md#microbit-2-python-hackers).

Every program on the pages already runs in python.microbit.org's simulator in the [code tests](../../TESTS.md#microbit-code-tests); what's here is what only real parts can show.

## The drivers on real parts
Written 19 December 2026 from the data sheets, tried only in the simulator.
- [ ] **The screen** (`oled.py`): it talks to the screen the same way as Kuro's first breadboard screen demo (`microbit/first_microbit_breadboard`, run on a real screen on 8 December 2026: the same set-up commands, 400 kHz, a page at a time), so it should work. Check the drawing is the right way up, that `oled.show()` (about 25 ms) is quick enough for the Etch-a-Sketch and the Game of Life, and that the micro:bit's 5 × 5 font is readable on it.
- [ ] **The card reader** (`cards.py`): does it find the reader (not "No card reader found"), read the card's and fob's numbers, and with MISO on 14 and MOSI on 15? How long does `cards.read()` take with no card (the alarm loop waits on it)?
- [ ] **Infrared** (`ir.py`): is the [USB light strip](BOM.md#7-infrared)'s remote infrared and NEC, does `ir.receive()` read it, and are its ON and OFF button numbers 192 and 64 as the handout says (fix the codes in the Week 3 pages if not)? Does sending them switch the strip on and off, does a recorded light show play, and how many recordings fit in memory? And a Samsung and a Sony TV remote, if anyone has one (the code tests check the decoding with made-up timings only)? Does `pin0.set_analog_period_microseconds(26)` really give 38 kHz (the docs say 256 µs is the shortest; the V2's code suggests not)? Do `ir.send()` and `ir.replay()` reach another micro:bit's receiver, and from how far? Is a recording a little short (each time is measured slightly late): if replays fail, add a few microseconds to each.

## Around the class
- [ ] **The classroom TV** (Week 3's class demo): where's its remote kept, does Record and replay copy its mute button, and from how close?
- [ ] **The lock-picking webcam** (Week 4): which of the cupboard's webcams focus close enough to show the see-through lock's pins on the TV?
- [ ] **The staying safe page** ([staying_safe.md](staying_safe.md)): Kuro to read it before families get it, especially "Photos, and threats" (right for the students' ages?).
- [ ] **The alarmed door** (Week 4): does the card reader (about 40 mm wide) leave room for the PIR in f16 to f18? And does the 5609 breakout's pin order match the diagrams (`HEADER` in `Microbit/tools/draw_wiring.py`)?
- [ ] **The light strip's photo:** the club's strip in the photo `leds_breadboard.jpg` (this folder, not used on any page, nor are its `.gif` and `.mp4`) has a **green** data wire: that's probably the strip's own 3-pin lead (M5Stack's: red, white, green), not the converter (the diagrams say the converter's data wire is **yellow**). Once that's settled, move the photo to `photos/` or delete it.

## Every week's circuit, on the test kit's 5609
Build each one and run its code, in the simulator and for real, **with the test kit's parts**.
- [ ] **Week 1:** `pin8.set_pull(pin8.PULL_UP)` reading 0 when pressed; the tall button across the gap (e20, f20, e22, f22); `pin=None` stopping the red LED flickering; the knob's leg spacing (f19, f21, f23); the RGB LED's leg order (red, −, green, blue) and `write_analog` on 13, 14 and 15 at once. Time it: is blink, traffic lights, crossing and colour knob too much for one hour? (Fine if slower pairs stop at the crossing.)
- [ ] **Week 2:** the screen with hammer headers on 19 and 20 and `oled.py`; its pin order. The distance sensor: Week 2's `distance()` (`time_pulse_us` on pin 2, a 10 µs ping on pin 1), powered from i25 alongside the screen (enough 3V for both?), and the parking sensor's `music.pitch` in the loop (does it slow the readings?). The controller: four buttons on 13 to 16 with pull-ups (are pins 13 to 16 free when the card reader's driver isn't imported?). The Etch-a-Sketch and the Game of Life on a real screen: fast enough?
- [ ] **Week 3:** the TSOP38238 receiver at 3 V on pin 8 with `ir.py` (see the drivers above); does a micro:bit hear its own LED? Can a phone camera see the remote and the LED?
- [ ] **Week 4:** the safe on **A** and **B** (for challenge 1, do presses during a 30-second `sleep` still count, through `was_pressed()`?), the leaky safe's `secret[:len(typed)]`. The Joy-it card reader with `cards.py` (see the drivers above): does it come with a card and fob, and its pins fitted? How close must a card be? Then the door_alarm build: card reader, PIR (pin 8, 3 V, warm-up), door sensor (Blocks to Python's MC-38, pin 12, pull-up: its bare leads on crocodile clips, onto male-to-male jumper wires in row i: do the clips hold?), screen, all powered from the + and − lines, in one loop (`cards.read()`, the logo, then `watch()`). Is it all too much for one hour? Time the lock-picking demo. The distance sensor (Adafruit RCWL-1601, 3 V, USB **and** batteries, **sonar** on 1 and 2, 0 with no echo) for the tripwire challenge.
- [ ] **Week 5:** messages up to 29 letters; the door's 3-second `sleep` (messages that arrive meanwhile wait in the queue: is that a problem?). How far does it reach in our room? The key exchange on two real micro:bits (both should show 2: the code tests check the maths). Is radio plus codes too much for one hour?
- [ ] **Week 6:** try two vaults end to end (build, attack, report, fix): do they fit an hour? The pin table (two parts together, a moved part); the light strip on pin 0 from the + line; several drivers in one program (memory: the screen's 1 KB, the card reader and infrared together).

## Photos to take
As you build the test kit, for the handouts: just the kit, never students; plain background, landscape, good light. Save them in the course's `photos/` folder with these names, and Claude crops them and adds them to the weeks that use them:
- [ ] the hammer headers on pins 19 and 20 (`headers.jpg`)
- [ ] an LED's long and short legs (`led_legs.jpg`)
- [ ] a button across the middle gap (`button_gap.jpg`)
- [ ] the screen's pin labels (`screen_labels.jpg`)
- [ ] the distance sensor's labels (`distance_labels.jpg`)
- [ ] the infrared receiver's dome and legs (`ir_receiver.jpg`)
- [ ] the card reader's pins (`card_reader_pins.jpg`)
- [ ] the PIR's dome and pins (`pir.jpg`)
- [ ] the door sensor and its magnet (`door_sensor.jpg`)
- [ ] a whole kit box laid out (`kit_box.jpg`)
