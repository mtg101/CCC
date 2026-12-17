# Testing on real micro:bits: micro:bits: Blocks to Python
Back to the [course plan](README.md). What still has to be tried on a real micro:bit V2 before the course runs. The kit's all here (counted 17 December 2026), and the strip's first checks are done.

**Only the parts that really need testing** are here: the light strip, the fruit piano and crocodile clips (Week 2, and the strip again in Week 5), and the radio treasure hunt (Week 6). The small tutorials aren't: they're still being refined, they're short, and Class 5 of the Scratch course already tried the sensors, radio and downloading on real micro:bits with students. Code that only needs the editor (does it compile, flip to Blocks, give the answer the page says) is tested automatically instead: see [the end of this page](#checked-in-the-simulator-instead).

**How to use it:** tick each box as you go, and jot what really happened next to anything that didn't match (a number, an error message, "too quiet"). Then hand the page back to Claude: each test names the page to change if it fails.

Three sessions, by what's on the table:
1. [At home: the treasure hunt, on two micro:bits](#session-1-at-home-the-treasure-hunt-on-two-microbits) (about 30 minutes). Can be done now.
2. [At home with the kit: the strip, clips and fruit](#session-2-at-home-with-the-kit-the-strip-clips-and-fruit) (about 1 hour). Can be done now.
3. [At the club: our floor, for the treasure hunt](#session-3-at-the-club-our-floor-for-the-treasure-hunt) (about 30 minutes): which rooms, and the real signal levels.

## Session 1: at home: the treasure hunt, on two micro:bits
**You need:** 2 micro:bit V2s, 2 battery packs with fresh batteries, a USB data cable, a laptop with Chrome or Edge, and a phone.

The real levels have to be found on our floor ([session 3](#session-3-at-the-club-our-floor-for-the-treasure-hunt)): this is to check the code works and to get a first idea.
- [ ] **The beacon** ([Week 6](week_6.md#start-here-the-beacon)) on one micro:bit, battery on.
- [ ] **Detector step 1** ([tutorial](tutorials/w6_detector.md)): write down the strength **right next to it**, **across a room**, **one room away** and **two rooms away**. The page says about -40 next to it and about -100 far away.
- [ ] **Step 2's levels:** with -100 giving 0 and -46 giving 9, does the level go up as you walk closer, and is it 9 only when you're right next to it?
- [ ] **Step 3's average of 5:** steadier when you stand still? Still quick enough when you walk?
- [ ] **Step 4's beep:** can you hear it going higher as you get closer?
- [ ] **A quieter beacon:** `power=1` ([Week 6's More](week_6.md#more)): harder, but still findable across a room?
- [ ] **Lost it?** ([challenge 2](tutorials/w6_challenges.md)): switch the beacon off. Does the detector go to 0 after a second?
- [ ] **Which way is it?** ([challenge 1](tutorials/w6_challenges.md)): detector against your chest, turn round slowly. Does the level change enough to tell which way the beacon is?
- [ ] **Found it, both ends** ([challenge 7](tutorials/w6_challenges.md)): does the beacon hear `"found"` with `radio.receive()` between its beeps, and play its tune?

## Session 2: at home with the kit: the strip, clips and fruit
**You need:** the same 2 micro:bits, battery packs, cable and laptop as session 1, plus **one** light strip (still whole), 3 male-to-male jumper wires, 7 crocodile leads, a banana, 2 easy peelers, a soft pencil (2B or darker) and paper, a spoon and some foil, your speaker on its aux lead, and one of the club's headsets if you can get one.

### The strip, before cutting the other 6

![Testing a whole strip: the converter that came with it plugs into the strip's input end, male-to-male jumper wires push into the converter's Grove plug, and crocodile clips join them to pin 0 (data), 3V (power) and GND.](diagrams/strip_test.png)

- [x] **The plug** (17 December 2026): the Grove cables we bought don't fit (two plugs), but male-to-male jumper wires pushed into the strip's own converter work. Are the converter's colours **yellow** data, **red** power, **black** GND, with a **white** one spare? (Every diagram and page says yellow, red, black.)
- [x] **The clips** (17 December 2026): the crocodile clips grip the jumper wires, and the strip works.
- [ ] **Light it** ([light strip guide](christmas_lights.md#step-1-light-it-up) Step 1, in MakeCode): pin 0 to yellow, 3V to red, GND to black, brightness 40. Red? (If green, the colour order is wrong: which format works?)
- [x] **All 30 lights at brightness 40** on the micro:bit's 3V (17 December 2026): all 30 work, with the micro:bit on USB. Not tried yet: on a battery pack. The strips stay whole for this course: cutting waits for the strip clips (see [PLAN](../../PLAN.md)).
- [x] **A resistor?** (17 December 2026): not needed, it works without one.
- [ ] **Step 2, the rainbow chase:** smooth?
- [ ] **The Python** ([Week 5's strip page](tutorials/w5_light_strip.md)): `neopixel.NeoPixel(pin0, 30)` and the `fill` program: red, then blue?

### Week 2's fruit piano and clips
- [ ] **The fruit piano** ([tutorial](tutorials/w2_fruit_piano.md)): GND to an easy peeler held in one hand, pin 1 to the banana, pin 2 to the other easy peeler. Do the clips hold when they bite the peel? Does tapping each fruit play its note, every time? Does letting go of the GND orange stop it? Does the logo's note play?
- [ ] **What conducts?** The spoon and foil (should work), paper and a plastic ruler (shouldn't). Then the **pencil line**: does a thick 2B line set off pin 1? (If not, the pencil comes off the page and out of [KIT.md](KIT.md).)
- [ ] **Sound on crocodile clips:** pin 0 to the plug's tip, GND to the part nearest the cable. Your speaker: loud? The headset: loud or quiet (hold it away from your ears first), and does GND need the next part along? Then **set built-in speaker OFF**: only the clips play?
- [ ] **Sound and the strip together:** a tune while the strip's lit. Does the strip flicker or go wrong colours? If so, does **set audio pin enabled false** (in MakeCode) and `pin=None` (in MicroPython) fix it? (If it flickers, the fix goes on Week 2's handout.)

### Radio and the strip, with both micro:bits
- [ ] **A remote control** ([Week 2's Today](week_2.md#today), step 3): A on one micro:bit sends 1, the other's strip goes red.
- [ ] **A long-distance piano:** tap the fruit, the note plays on the other micro:bit.

## Session 3: at the club: our floor, for the treasure hunt
Downloads on the school's laptops already work, and the handouts cover MakeCode's Python and JavaScript switch, so this is only Week 6's rooms. **You need:** 2 micro:bits with battery packs, after class on any Saturday.
- [ ] **Agree which rooms are ours** for the hunt, and whether students can use them, with the Club Manager or the school.
- [ ] **The real levels:** the beacon in the classroom; write down the detector's strength in the classroom, at the classroom door, in each of our rooms, and at the far end of the floor. Do -100 to -46 suit those (0 at the far end, 9 only right next to it)? If not, what numbers would? (They go in [the detector page](tutorials/w6_detector.md)'s Step 2 and [the tests page](tutorials/w6_tests.md).)
- [ ] **`power=1`** on our floor: still findable from the next room?

## Checked in the simulator instead
Code that only needs the editor is tested **automatically**, every week, by the [micro:bit code tests](../../TESTS.md#microbit-code-tests): every piece of Python on this course's pages (and an answer to each challenge) runs in the real MakeCode and python.microbit.org, headless, checking for red squiggles, that it flips to Blocks, and that it shows what the page says. So `range(4, -1, -1)`, the read-the-code answers, `2 ** 100`, the bug hunt's squiggles, the tests page's `AssertionError` and the rest need no micro:bit.

The editors' own buttons were checked once, headless, on 15 December 2026, and all work as the pages say:
- **Week 3:** Enter after a `:` pushes the next line in, and Backspace comes back out; typing `basic.` pops up the list (`show_number`, `show_leds`, `show_icon`...).
- **Week 4:** **set text list to array of** and **get value at** are in **Arrays** (under **Advanced**); Ctrl+H opens find and replace, with **Replace all**; the debugger as [its page](tutorials/w4_debugger.md) describes it: the bug button under the simulator, a red dot left of a line number, the green restart arrows, **Step over**, **Step into**, **Continue**, and **Variables** showing `x` in the loop and `roll` in the dice.
- **Week 5:** python.microbit.org has **Reference**, **Ideas** and **API** down the left, the simulator's ▶ and sensor sliders, **Show serial**, and a **Data log**.
- **Week 1:** all 14 MakeCode tutorials open.
