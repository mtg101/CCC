# Testing on real micro:bits: micro:bits: Blocks to Python
Back to the [course plan](README.md). **None of this has to be done before the course** (decided 17 December 2026): if the fruit won't work, students hold and touch the crocodile clips' metal instead (and working out fruit against fingers is part of the fun), and students measure the treasure hunt's levels themselves. It's here as a checklist for anyone who wants to try things on a real micro:bit V2 first, or when something goes wrong in class. The kit's all here (counted 17 December 2026), and the light strip lights up on the micro:bit's 3V (crocodile clips on a 3-pin JST lead plugged onto it, its wires' ends stripped), and shows every colour when the clips grip firmly (a loose clip shows only red). Tested 18 December 2026.

**Only the parts that really need testing** are here: the fruit piano, crocodile clips, and sound and radio with the light strip (Week 2), and the radio treasure hunt (Week 6). The small tutorials aren't: they're still being refined, they're short, and Class 5 of the Scratch course already tried the sensors, radio and downloading on real micro:bits with students. Code that only needs the editor (does it compile, flip to Blocks, give the answer the page says) is tested automatically instead: see [the end of this page](#checked-in-the-simulator-instead).

**How to use it:** tick each box as you go, and jot what really happened next to anything that didn't match (a number, an error message, "too quiet"). Then hand the page back to Claude: each test names the page to change if it fails.

Three sessions, by what's on the table:
1. [At home: the treasure hunt, on two micro:bits](#session-1-at-home-the-treasure-hunt-on-two-microbits) (about 30 minutes). Can be done now.
2. [At home with the kit: the strip, clips and fruit](#session-2-at-home-with-the-kit-the-strip-clips-and-fruit) (about 1 hour). Can be done now.
3. [At the club: our rooms, for the treasure hunt](#session-3-at-the-club-our-rooms-for-the-treasure-hunt) (about 10 minutes): which rooms, and a quick check the signal changes from room to room.

## Session 1: at home: the treasure hunt, on two micro:bits
**You need:** 2 micro:bit V2s, 2 battery packs with fresh batteries, a USB data cable, a laptop with Chrome or Edge, and a phone.

Students measure the real levels in class and choose their own numbers (the [detector](tutorials/w6_detector.md)'s Steps 3 and 4), so this only checks the code works, and that the strength changes enough with distance for that to be worth doing.
- [ ] **The beacon** ([Make your beacon](tutorials/w6_beacon.md)): does the tower's wave play each time it beeps? on one micro:bit, battery on.
- [ ] **Detector Steps 1 and 2** ([tutorial](tutorials/w6_detector.md)): does the strength change as you walk away and back? Is it steadier after Step 2's average?
- [ ] **Step 3's measuring:** write down the strength right next to it, across a room, one room away and two rooms away. Different enough to tell apart (at least 10 or so between each)? If they're all about the same, the measuring part of the class won't work: tell Claude.
- [ ] **Step 4's levels**, with your own `NEAR` and `FAR`: does the level go up as you walk closer? Does changing `NEAR` change where it reaches 9?
- [ ] **Step 5's pulse:** does the number flash bright once a second, then dim? Switch the beacon off: do the pulses stop?
- [ ] **Step 6's beep:** can you hear it going higher as you get closer?
- [ ] **A quieter beacon:** `power=1` ([Week 6's More](week_6.md#more)): harder, but still findable across a room?
- [ ] **Lost it?** ([challenge 2](tutorials/w6_challenges.md)): switch the beacon off. Does the detector go to 0 after 3 seconds?
- [ ] **Which way is it?** ([challenge 1](tutorials/w6_challenges.md)): detector against your chest, turn round slowly. Does the level change enough to tell which way the beacon is?
- [ ] **Found it, both ends** ([challenge 7](tutorials/w6_challenges.md)): does the beacon hear `"found"` with `radio.receive()` between its beeps, and play its tune?

## Session 2: at home with the kit: the strip, clips and fruit
**You need:** the same 2 micro:bits, battery packs, cable and laptop as session 1, plus **one** light strip with a JST lead plugged on (its wires' ends stripped), 7 crocodile leads, a banana, 2 easy peelers, a soft pencil (2B or darker) and paper, a spoon and some foil, your speaker on its aux lead, and one of the club's headsets if you can get one.

### Week 2's fruit piano and clips
- [ ] **The fruit piano** ([tutorial](tutorials/w2_fruit_piano.md)): GND to an easy peeler held in one hand, pin 1 to the banana, pin 2 to the other easy peeler. Do the clips hold when they bite the peel? Does tapping each fruit play its note, every time? Does letting go of the GND orange stop it? Does the logo's note play?
- [ ] **What conducts?** The spoon and foil (should work), paper and a plastic ruler (shouldn't). Then the **pencil line**: does a thick 2B line set off pin 1? (If not, the pencil comes off the page and out of [KIT.md](KIT.md).)
- [ ] **Sound on crocodile clips:** pin 0 to the plug's tip, GND to the part nearest the cable. Your speaker: loud? The headset: loud or quiet (hold it away from your ears first), and does GND need the next part along? Then **set built-in speaker OFF**: only the clips play?
- [ ] **Sound and the strip together:** a tune while the strip's lit. Does the strip flicker or go wrong colours? If so, does **set audio pin enabled false** (in MakeCode) and `pin=None` (in MicroPython) fix it? (If it flickers, the fix goes on Week 2's handout.)

### Radio and the strip, with both micro:bits
- [ ] **A remote control** ([Week 2's Today](week_2.md#today), step 3): A on one micro:bit sends 1, the other's strip goes red.
- [ ] **A long-distance piano:** tap the fruit, the note plays on the other micro:bit.

## Session 3: at the club: our rooms, for the treasure hunt
**You need:** 2 micro:bits with battery packs, after class on any Saturday before Week 6 (about 10 minutes).
- [ ] **Agree which rooms are ours** for the hunt, and whether students can use them, with the Club Manager or the school.
- [ ] **A quick walk:** the beacon in the classroom, the detector (Steps 1 and 2) in each of our rooms. Does the strength still change from room to room on our floor? (Students do the real measuring in class.)

## Checked in the simulator instead
Code that only needs the editor is tested **automatically**, every week, by the [micro:bit code tests](../../TESTS.md#microbit-code-tests): every piece of Python on this course's pages (and an answer to each challenge) runs in the real MakeCode and python.microbit.org, headless, checking for red squiggles, that it flips to Blocks, and that it shows what the page says. So `range(4, -1, -1)`, the read-the-code answers, `2 ** 100`, the bug hunt's squiggles, the tests page's `AssertionError` and the rest need no micro:bit.

The editors' own buttons were checked once, headless, on 15 December 2026, and all work as the pages say:
- **Week 3:** Enter after a `:` pushes the next line in, and Backspace comes back out; typing `basic.` pops up the list (`show_number`, `show_leds`, `show_icon`...).
- **Week 4:** **set text list to array of** and **get value at** are in **Arrays** (under **Advanced**); Ctrl+H opens find and replace, with **Replace all**; the debugger as [its page](tutorials/w4_debugger.md) describes it: the bug button under the simulator, a red dot left of a line number, the green restart arrows, **Step over**, **Step into**, **Continue**, and **Variables** showing `x` in the loop and `roll` in the dice.
- **Week 5:** python.microbit.org has **Reference**, **Ideas** and **API** down the left, the simulator's ▶ and sensor sliders, **Show serial**, and a **Data log**.
- **Week 1:** all 14 MakeCode tutorials open.
