# Testing on real parts: micro:bits: Python Hackers
> **Parked (1 January 2027): not kept up to date.** This is Python Hackers' page as it stood when the course became [micro:bit to Pico](../README.md). Its Weeks 1 and 2 carried on there, with their own [guide](../assistant_guide.md), [KIT](../KIT.md), [BOM](../BOM.md) and [device tests](../device_tests.md); the rest is [parked](README.md). Nothing here is to be bought.

Back to the [course summary](../README.md). What to try with the **test kit** (one of each exact part on the [BOM](BOM.md#the-test-kit-one-of-each-first), about £64 plus postage, and Kuro's own robot) before ordering for the class: legs, sizes, pin orders and brightness differ between makers, and the handouts and diagrams have to match what's in the students' boxes. Fix the handouts and diagrams to match what really works. The to-dos are in [PLAN](../../../PLAN.md#microbit-2-microbit-to-pico).

Every program on the pages already runs in python.microbit.org's simulator in the [code tests](../../../TESTS.md#microbit-code-tests); what's here is what only real parts can show.

**What the robot taught us (22 December 2026):** real parts can need more than the simulator shows. Its infrared needed a fix to `ir.py` (pin 16 wasn't set up as an input), and its line sensors needed their dials setting. So try **every** part here with the real Python from the pages, even the ones that "should work", and when one doesn't, note what it did instead.

## The drivers on real parts
Written 19 December 2026 from the data sheets, tried only in the simulator.
- [ ] **The screen** (`oled.py`): it talks to the screen the same way as Kuro's first breadboard screen demo (`microbit/first_microbit_breadboard`, run on a real screen on 8 December 2026: the same set-up commands, 400 kHz, a page at a time), so it should work. Check the drawing is the right way up, that `oled.show()` (about 25 ms) is quick enough for the Etch-a-Sketch and the Game of Life, and that the micro:bit's 5 × 5 font is readable on it.
- [x] **The robot** (`robot.py`, on Kuro's Keyestudio; all right, 22 December 2026, with `check_robot.py`): do `drive(50, 50)` and `drive(-50, -50)` turn both wheels the right way, and the headlights show the right colours (Kuro's [check_robot.py](../robot/check_robot.py) does it)? Do the line sensors read 1 on black tape, and `distance()` give centimetres, and 0 with nothing in front?
- [x] **The light strip's remote, read** (`ir.py`; Kuro, 31 December 2026, on his robot's receiver, pin 16): the [USB light strip](BOM.md#6-infrared)'s remote is infrared (a phone's camera sees it) and NEC: `ir.record()` gives 67 times, starting near 9100 and 4400. `ir.receive()` reads it: ON is `0x00F7C03F` (192) and OFF `0x00F740BF` (64), as Week 5's pages say, so nothing to fix. Its address is two bytes, `00F7` (extended NEC). **Found:** a program that scrolls or sleeps between listens half-catches the next press (a recording of 35, starting mid-signal), so listening loops mustn't scroll.
- [ ] **Infrared, sending** (`ir.py`): does sending ON and OFF switch the strip on and off, does a recorded light show play, and how many recordings fit in memory? And a Samsung and a Sony TV remote, if anyone has one (the code tests check the decoding with made-up timings only)? Does `pin0.set_analog_period_microseconds(26)` really give 38 kHz (the docs say 256 µs is the shortest; the V2's code suggests not)? Do `ir.send()` and `ir.replay()` reach another micro:bit's receiver, and from how far? Is a recording a little short (each time is measured slightly late): if replays fail, add a few microseconds to each.

## Around the class
- [ ] **The classroom TV** (Week 5's class demo): where's its remote kept, does Record and replay copy its mute button, and from how close?
- [ ] **Floor space for 6 robots in use (3 with 4 robots, the cheaper option)** (Weeks 3 to 5): about 2 m × 1 m each, clear of the doors. Do the line sensors see black tape on lining paper on our floor, and does masking tape hold the paper down?
- [ ] **The staying safe page** ([staying_safe.md](staying_safe.md)): Kuro to read it before families get it, especially "Photos, and threats" (right for the students' ages?).
- [ ] **The 5609 breakout's pin order:** does it match the diagrams (`HEADER` in `Microbit/tools/draw_wiring.py`)?
- [ ] **The light strip's photo:** the club's strip in the photo `leds_breadboard.jpg` (this folder, not used on any page, nor are its `.gif` and `.mp4`) has a **green** data wire: that's probably the strip's own 3-pin lead (M5Stack's: red, white, green), not the converter (the diagrams say the converter's data wire is **yellow**). Once that's settled, move the photo to `photos/` or delete it.

## Every week's circuit, on the test kit's 5609
Build each one and run its code, in the simulator and for real, **with the test kit's parts**.
- [ ] **Week 1:** `pin8.set_pull(pin8.PULL_UP)` reading 0 when pressed; the tall button across the gap (e20, f20, e22, f22); `pin=None` stopping the red LED flickering; the knob's leg spacing (one knob checked with the multimeter, 31 December 2026: about 10 kΩ end to end, the middle leg sweeping smoothly; still to find, on a breadboard: f19, f21, f23: the knob bought is Amazon's small blue one, its legs in a triangle, not The Pi Hut's with legs in a row, so find which holes put each leg in its own row, and fix [the knob's page](../tutorials/w1_knob.md) and diagram to match); the RGB LED's leg order (red, −, green, blue) and `write_analog` on 13, 14 and 15 at once. Time it: is blink, traffic lights, crossing and colour knob too much for one hour? (Fine if slower pairs stop at the crossing.)
- [ ] **Week 2:** the screen with hammer headers on 19 and 20 and `oled.py`; its pin order. The controller: four buttons on 13 to 16 with pull-ups. The Etch-a-Sketch and the Game of Life on a real screen: fast enough?
- [ ] **Week 3 (Kuro's robot):** Start here drives for a second on **A**. Is `TURN = 450` near a quarter turn on our floor, and does the square close up? Does the robot pet stop before a hand, and back off? How long does a set of batteries last?
- [ ] **Week 4 (Kuro's robot):** Start here's line sensors on the screen (done 22 December 2026: they needed their dials setting, now a Start here step; the line follower then went round the track sheet in the box at `SPEED = 35`); still to try: the follower on a taped road on lining paper: how sharp a bend can it take at `SPEED = 35`? Does remembering the last turn find the line again? Does the self-driving car stop for a hand and a pencil case?
- [ ] **Week 5:** the TSOP38238 receiver at 3 V on pin 8 with `ir.py` (see the drivers above); does a micro:bit hear its own LED? Can a phone camera see the remote and the LED? The hijack: does the robot hear the remote by radio across the room, and does Eve's replay drive it? The rolling code's window of 5. Is infrared plus the hijack too much for one hour?
- [ ] **Week 6:** the safe on **A** and **B** (for challenge 1, do presses during a 30-second `sleep` still count, through `was_pressed()`?), the leaky safe's `secret[:len(typed)]`. Then the burglar alarm: PIR (pin 8, 3 V, warm-up), door sensor (Blocks to Python's MC-38, pin 12, pull-up: its bare leads on crocodile clips, onto male-to-male jumper wires in f9 and f13: do the clips hold?), screen, all powered from the + and − lines, in one loop. Secret messages on 4 real micro:bits: messages up to 29 letters, and the key exchange (both should show 2: the code tests check the maths). Is the safe, the alarm, secret messages and the phish too much for one hour? (Fine if slower pairs stop after fooling the sensors: the phish is all together at the end.)

## Photos to take
As you build the test kit, for the handouts: just the kit, never students; plain background, landscape, good light. Save them in the course's `photos/` folder with these names, and Claude crops them and adds them to the weeks that use them:
- [ ] the hammer headers on pins 19 and 20 (`headers.jpg`)
- [ ] an LED's long and short legs (`led_legs.jpg`)
- [ ] a button across the middle gap (`button_gap.jpg`)
- [ ] the screen's pin labels (`screen_labels.jpg`)
- [ ] the infrared receiver's dome and legs (`ir_receiver.jpg`)
- [ ] a built robot, from the front and underneath, showing the line sensors (`robot.jpg`, `robot_under.jpg`)
- [ ] the line sensors' two dials, RP1 and RP2, with the tiny flat screwdriver in one (`robot_dials.jpg`), for Week 4's tuning step
- [ ] a taped road on lining paper (`road.jpg`)
- [ ] the PIR's dome and pins (`pir.jpg`)
- [ ] the door sensor and its magnet (`door_sensor.jpg`)
- [ ] a whole kit box laid out (`kit_box.jpg`)
