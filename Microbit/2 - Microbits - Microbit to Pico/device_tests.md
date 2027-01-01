# Testing on real parts: micro:bits: micro:bit to Pico
Back to the [course summary](README.md). What only real parts can show, in two lots: Weeks 1 and 2's circuits on the micro:bit (drafted, with the parts Kuro [already has](PURCHASES.md)), and what to find out about the Pico before Weeks 3 to 6 are written. Fix the handouts and diagrams to match what really works. The to-dos are in [PLAN](../../PLAN.md#microbit-2-microbit-to-pico).

Every program on Weeks 1 and 2's pages already runs in python.microbit.org's simulator in the [code tests](../../TESTS.md#microbit-code-tests).

**What the robot taught us (22 December 2026):** real parts can need more than the simulator shows. So try **every** part here with the real Python from the pages, even the ones that "should work", and when one doesn't, note what it did instead.

## Weeks 1 and 2, on a 5609
Build each one and run its code, in the simulator and for real, with the exact parts on the [BOM](BOM.md).
- [ ] **The screen's driver** (`oled.py`, written 19 December 2026 from the data sheet, tried only in the simulator): it talks to the screen the same way as Kuro's first breadboard screen demo (run on a real screen on 8 December 2026), so it should work. Check the drawing is the right way up, that `oled.show()` (about 25 ms) is quick enough for the Etch-a-Sketch and the Game of Life, and that the micro:bit's 5 × 5 font is readable on it.
- [ ] **Week 1:** `pin8.set_pull(pin8.PULL_UP)` reading 0 when pressed; the tall button across the gap (e20, f20, e22, f22); `pin=None` stopping the red LED flickering; the knob's leg spacing (one knob checked with the multimeter, 31 December 2026: about 10 kΩ end to end, the middle leg sweeping smoothly; still to find, on a breadboard: the knob bought is Amazon's small blue one, its legs in a triangle, so find which holes put each leg in its own row, and fix [the knob's page](tutorials/w1_knob.md) and diagram to match); the RGB LED's leg order (red, −, green, blue) and `write_analog` on 13, 14 and 15 at once. Time it: is blink, traffic lights, crossing and colour knob too much for one hour? (Fine if slower pairs stop at the crossing.)
- [ ] **Week 2:** the screen with hammer headers on 19 and 20 and `oled.py`; its pin order. The controller: four buttons on 13 to 16 with pull-ups. The Etch-a-Sketch and the Game of Life on a real screen: fast enough?
- [ ] **The 5609 breakout's pin order:** does it match the diagrams (`HEADER` in `Microbit/tools/draw_wiring.py`)?

## The Pico: to find out before Weeks 3 to 6 are written
With one of the club's Pico kits. Nothing here has been tried.
- [ ] **What's in the kits:** the bag of small parts, the two round black parts (buzzers?), and that all 10 match. Put it in [CUPBOARD.md](../../CUPBOARD.md#raspberry-pi-pico-kits-10-counted-12-december-2026).
- [ ] **MicroPython onto a Pico,** from a laptop with nothing installed: hold the Pico's button while plugging it in, and drag the file on. How long for 10?
- [ ] **The web editor on a school laptop:** does [ViperIDE](https://viper-ide.org/) find the Pico in Chrome or Edge, run a blink, and save a program onto it? Do the school's filters let it through? Is it simple enough for the class, and what does a student see when their code has a mistake?
- [ ] **Week 1's circuits on the Pico's breadboard:** an LED, the button, the knob and the RGB LED, with the same parts. Which pins, and does the Pico sit so its pin names can be read?
- [ ] **The screen on the Pico:** the same OLED, with MicroPython's own driver for it copied on. What has to change in Week 2's programs?
- [ ] **A pretend Pico for home:** [Wokwi](https://wokwi.com/) with no account: can a student open it, paste their code and run it? Do the school's filters let it through?
- [ ] **C:** the same blink in C on Wokwi's pretend Pico. Can the compiled program be downloaded and dragged onto a real Pico? If not, try it on one of the club's Raspberry Pis.
- [ ] **The club's Raspberry Pis:** which model, which system, what's installed (Thonny?), and when the club's Python course uses them.
- [ ] **The race:** one drawing program in MicroPython and in C on a real Pico. How much faster is C, and can you see it?

## Left over from Python Hackers
- [ ] **The light strip's photo:** the club's strip in the photo `leds_breadboard.jpg` (this folder, not used on any page, nor are its `.gif` and `.mp4`) has a **green** data wire: that's probably the strip's own 3-pin lead (M5Stack's: red, white, green), not the converter (the diagrams say the converter's data wire is **yellow**). Once that's settled, move the photo to `photos/` or delete it.
- What was still to try for the robot and hacking weeks is with them: [python_hackers/device_tests.md](python_hackers/device_tests.md). Done there, and still true: the robot's driver works on Kuro's robot (22 December 2026), and the light strip's remote is infrared and NEC (31 December 2026).

## Photos to take
As you build, for the handouts: just the kit, never students; plain background, landscape, good light. Save them in the course's `photos/` folder with these names, and Claude crops them and adds them to the weeks that use them:
- [ ] the hammer headers on pins 19 and 20 (`headers.jpg`)
- [ ] an LED's long and short legs (`led_legs.jpg`)
- [ ] a button across the middle gap (`button_gap.jpg`)
- [ ] the screen's pin labels (`screen_labels.jpg`)
- [ ] a whole kit box laid out (`kit_box.jpg`)
- [ ] a Pico kit laid out, and a Pico in its breadboard (`pico_kit.jpg`, `pico_breadboard.jpg`)
