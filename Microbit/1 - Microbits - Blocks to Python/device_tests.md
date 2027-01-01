# Testing on real micro:bits: micro:bits: Blocks to Python
Back to the [course summary](README.md). **Only what's still to do is here** (tidied 31 December 2026): a test comes off this page once it's done. It's also a checklist for when something goes wrong in class.

**Done, and taken off** (tidied again 31 December 2026): from 22 December 2026, Week 2's fruit piano and clips, what conducts, sound on crocodile clips, the door sensors (one tried: they're simple switches, and 20 gives 6 spares over Week 2's 14), the light strip in Blocks, radio with the strip, and Week 5 on a real micro:bit (sending, the talking, the strip in Python, tracker beats). Week 2's remote alarm needs nothing more (decided 31 December 2026: its parts were all tried, and the rest isn't needed), and Week 4's one check became a tip on [its page](tutorials/w4_secret_message.md). What they taught is on the pages: **set strip** goes first in **on start**, and a loose clip on the strip shows only red.

**Not tested, on purpose:** the foil pressure pad (if one fails in class, working out why is part of the class), and Week 6, where students work things out themselves (its checks are kept as optional), and which rooms are ours for the hunt, which is worked out on the day with the Club Manager or the school. Code that only needs the editor is tested automatically: see [the end of this page](#checked-in-the-simulator-instead).

**How to use it:** tick each box as you go, and jot what really happened next to anything that didn't match (a number, an error message, "too quiet"). Then hand the page back to Claude: each test names the page to change if it fails.

Two sessions, by what's on the table:
1. [At home with the kit](#session-1-at-home-with-the-kit): the four breadboard builds.
2. [Optional, at home: the treasure hunt, on two micro:bits](#session-2-optional-at-home-the-treasure-hunt-on-two-microbits) (about 30 minutes).

## Session 1: at home with the kit

### The breadboard stretches (written 30 December 2026)
More in Weeks 2 to 5: only if the parts are out. On the club's two breadboards and breakouts (given by Kuro: Kitronik's ordinary breakout, as the pages show, with no backing plate), with micro:bit to Pico's test kit. The code passes in the editors; none of this is tried on real parts.
- [ ] **[The colour knob](tutorials/w3_colour_knob.md)** (Week 3; the knobs are here, the LEDs and resistors come from Kitronik): do the knob's legs fit f19, f21 and f23, and is the middle leg the one that changes? The bar graph in Blocks, then red to blue on pins 13 and 15. Are the Blocks steps' block names right (**analog read pin**, **analog write pin**, **plot bar graph**)?
- [ ] **[The motion sensor](tutorials/w2_motion_sensor.md)** (Week 2): the pin order on ours (the page says VCC, OUT, GND), does it work on 3V, how long it takes to settle, and how long it stays on after someone moves. **digital read pin P8** in a **forever**: does the alarm go off once for each movement, with the 2-second pause?
- [ ] **[Spy on a remote control](tutorials/w4_spy_on_a_remote.md)** (Week 4, written 31 December 2026; the receiver's a TSOP38238): its leg order (the page says OUT, GND, VCC with the dome facing you), and does it work on 3V on pin 8? In MakeCode, with the Mini Car extension's **IrRemote** blocks (tried only on the robot's own receiver and remote, pin 16): does **connect IR receiver at P8** hear the light strip's remote, what numbers do ON and OFF give (not `ir.py`'s 192 and 64: these blocks number buttons their own way), and does the round **IR button** block go back to 0 between presses, or keep the last number (the lock's cross and a secret knock depend on it)? Does the robot's remote work too?
- [ ] **[The tiny screen](tutorials/w5_tiny_screen.md)** (Week 5): the pin order on ours (the page says GND, VCC, SCL, SDA), a name in big letters, and the knob's graph: is it fast enough to watch, one `oled.show()` for every dot?

## Session 2: optional, at home: the treasure hunt, on two micro:bits
**You need:** 2 micro:bit V2s, 2 battery packs, a USB data cable, a laptop with Chrome or Edge, and a phone.

Students measure the real levels in class and choose their own numbers (the [detector](tutorials/w6_detector.md)'s Steps 3 and 4), so this only checks the code works, and that the strength changes enough with distance for that to be worth doing.
- [ ] **The beacon** ([Make your beacon](tutorials/w6_beacon.md)): does the tower's wave play each time it beeps? on one micro:bit, battery on.
- [ ] **Detector Steps 1 and 2** ([tutorial](tutorials/w6_detector.md)): does the strength change as you walk away and back? Is it steadier after Step 2's average?
- [ ] **Step 3's measuring:** write down the strength right next to it, across a room, one room away and two rooms away. Different enough to tell apart (at least 10 or so between each)? If they're all about the same, the measuring part of the class won't work: tell Claude.
- [ ] **Step 4's levels**, with your own `NEAR` and `FAR`: does the level go up as you walk closer? Does changing `NEAR` change where it reaches 9?
- [ ] **Step 5's pulse:** does the number flash bright once a second, then dim? Switch the beacon off: do the pulses stop?
- [ ] **Step 6's beep:** can you hear it going higher as you get closer?
- [ ] **A quieter beacon:** `power=1` ([Week 6's More](week_6.md#more)): harder, but still findable across a room?
- [ ] **Lost it?** ([challenge 2](tutorials/w6_challenges.md)): switch the beacon off. Does the detector go to 0 after 3 seconds?
- [ ] **The hunt in Blocks** ([the treasure hunt in Blocks](tutorials/w6_blocks.md), for students struggling with Python): does its beacon and detector work, with the level going up as you walk closer? Then mix them: **does a Blocks detector hear a Python beacon**, and a Python detector a Blocks beacon? (The page says a Blocks detector may not hear a Python beacon: if it does, take that line off [the page](tutorials/w6_blocks.md) and [Week 6's](week_6.md).)
- [ ] **Which way is it?** ([challenge 1](tutorials/w6_challenges.md)): detector against your chest, turn round slowly. Does the level change enough to tell which way the beacon is?
- [ ] **Found it, both ends** ([challenge 7](tutorials/w6_challenges.md)): does the beacon hear `"found"` with `radio.receive()` between its beeps, and play its tune?

## Checked in the simulator instead
Code that only needs the editor is tested **automatically**, every week, by the [micro:bit code tests](../../TESTS.md#microbit-code-tests): every piece of Python on this course's pages (and an answer to each challenge) runs in the real MakeCode and python.microbit.org, headless, checking for red squiggles, that it flips to Blocks, and that it shows what the page says. So `range(4, -1, -1)`, the read-the-code answers, `2 ** 100`, the bug hunt's squiggles, the tests page's `AssertionError` and the rest need no micro:bit.

The editors' own buttons were checked once, headless, on 15 December 2026, and all work as the pages say:
- **Week 3:** Enter after a `:` pushes the next line in, and Backspace comes back out; typing `basic.` pops up the list (`show_number`, `show_leds`, `show_icon`...).
- **Week 4:** **set text list to array of** and **get value at** are in **Arrays** (under **Advanced**); Ctrl+H opens find and replace, with **Replace all**; the debugger as [its page](tutorials/w4_debugger.md) describes it: the bug button under the simulator, a red dot left of a line number, the green restart arrows, **Step over**, **Step into**, **Continue**, and **Variables** showing `x` in the loop and `roll` in the dice.
- **Week 5:** python.microbit.org opens on its **Home** page (**New project**, **My projects**, **Import**), then has **Reference**, **Ideas**, **API** and **Files** down the left, the simulator's ▶ and sensor sliders, **Show serial**, and a **Data log**.
- **Week 1:** all 14 MakeCode tutorials open.
