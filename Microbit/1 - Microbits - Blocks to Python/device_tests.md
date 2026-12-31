# Testing on real micro:bits: micro:bits: Blocks to Python
Back to the [course summary](README.md). **Sessions 1 and 2 are done before the course** (Week 2's strip and fruit, and Week 5: decided 21 December 2026, matching [PLAN](../../PLAN.md)): both were done on 22 December 2026: Week 2, door sensors and all, and Week 5's talking and light strip in Python (sending the first time on Python Hackers' robot). Sessions 3 and 4 stay optional: students measure the treasure hunt's levels themselves, and which rooms are ours is worked out on the day (it changes week to week, with other clubs using them). It's also a checklist for anyone who wants to try things on a real micro:bit V2 first, or when something goes wrong in class. The kit's all here (counted 17 December 2026, all but the strip clips), and the light strip lights up on the micro:bit's 3V (crocodile clips on a 3-pin JST lead plugged onto it, its wires' ends stripped), and shows every colour when the clips grip firmly (a loose clip shows only red). Tested 18 December 2026.

**Only the parts that really need testing** are here: the fruit piano, the light strip and the door sensors in Blocks (Week 2), and what only a real micro:bit shows in Week 5 (sending, how loud the talking is, the strip in Python, tracker beats). Week 6 needs no testing (students work things out themselves, and if the hunt goes wrong, that's good learning too), but its checks are kept, as optional, for when something goes wrong. The small tutorials aren't: they're still being refined, they're short, and Class 5 of the Scratch course already tried the sensors, radio and downloading on real micro:bits with students. Code that only needs the editor (does it compile, flip to Blocks, give the answer the page says) is tested automatically instead: see [the end of this page](#checked-in-the-simulator-instead).

**How to use it:** tick each box as you go, and jot what really happened next to anything that didn't match (a number, an error message, "too quiet"). Then hand the page back to Claude: each test names the page to change if it fails.

Four sessions, by what's on the table:
1. [At home with the kit: Week 2's strip, clips and fruit](#session-1-at-home-with-the-kit-week-2s-strip-clips-and-fruit), and the door sensors (about 1 hour 15 minutes).
2. [At home: Week 5 on a real micro:bit](#session-2-at-home-week-5-on-a-real-microbit) (about 45 minutes).
3. [Optional, at home: the treasure hunt, on two micro:bits](#session-3-optional-at-home-the-treasure-hunt-on-two-microbits) (about 30 minutes).
4. [At the club: our rooms, for the treasure hunt](#session-4-at-the-club-our-rooms-for-the-treasure-hunt) (about 10 minutes): a quick check the signal changes from room to room (optional).

## Session 1: at home with the kit: Week 2's strip, clips and fruit
**You need:** 2 micro:bit V2s, 2 battery packs, a USB data cable and a laptop with Chrome or Edge, plus **one** light strip with a JST lead plugged on (its wires' ends stripped), 7 crocodile leads, a banana, 2 easy peelers, a soft pencil (2B or darker) and paper, a spoon and some foil, your speaker on its aux lead, and one of the club's headsets if you can get one. For the door sensors: all 20 (with their magnets), 2 more crocodile leads, a small box and some sticky tape.

### Week 2's fruit piano and clips
- [x] **The fruit piano** (done 22 December 2026) ([tutorial](tutorials/w2_fruit_piano.md)): GND to an easy peeler held in one hand, pin 1 to the banana, pin 2 to the other easy peeler. Do the clips hold when they bite the peel? Does tapping each fruit play its note, every time? Does letting go of the GND orange stop it? Does the logo's note play?
- [x] **What conducts?** The spoon and foil (should work), paper and a plastic ruler (shouldn't). Then the **pencil line**: does a thick 2B line set off pin 1? (If not, the pencil comes off the page and out of [KIT.md](KIT.md).)
- [x] **Sound on crocodile clips:** pin 0 to the plug's tip, GND to the part nearest the cable. Your speaker: loud? The headset: loud or quiet (hold it away from your ears first), and does GND need the next part along? Then **set built-in speaker OFF**: only the clips play?
- [x] **Sound and the strip together:** a tune while the strip's lit, on pin 1. Does the strip stay steady? (It's on pin 1 so the sound, which also goes out of pin 0, can't upset it.)

### Week 2's door sensors
Bought 21 December 2026 (4 packs of 5, Hailege MC-38): tested 22 December 2026.
- [x] **One sensor, Steps 1 and 2** ([tutorial](tutorials/w2_door_alarm.md)): one wire to pin 2, the other to GND, either way round. Do the crocodile clips hold on the wires' bare ends, or do they slip off? Magnet close, side by side: a tick? Pulled away: a cross?
- [x] **How close?** Slide the magnet slowly towards the sensor: about how many centimetres apart does the tick come? Does it work if they're lined up end to end, or only side by side? (The tutorial says side by side.)
- [x] **Every time?** Open and shut it 10 times: one tick and one cross each time, or does it flicker between them?
- [x] **Not every sensor, decided 22 December 2026:** one tried, and that's enough: they're simple switches, and 20 gives 6 spares over Week 2's 14. One that doesn't work in class: swap it for a spare, and put it in a bag marked "broken".
- [x] **The door alarm** (now [the remote alarm](tutorials/w2_remote_alarm.md)), with both micro:bits: the magnet taped to a box's lid, the sensor beside it. Open the lid: does the other micro:bit play the siren?

### Week 2's remote alarm (the new layout: still to do)
Week 2 was rewritten on 29 December 2026 as one project, [a remote alarm](tutorials/w2_remote_alarm.md), with a foil pressure pad in Today and no fruit in class. The ticks above are from the old layout: the parts are the same (clips, door sensors, the strip, radio), but these are new. **You need:** 2 micro:bits, a light strip with its JST lead, 6 crocodile leads, a door sensor, masking tape, Blu Tack and a small box with a lid.
- [ ] **The touch sensor** ([tutorial](tutorials/w2_fruit_piano.md)): clip to clip, then a finger on each clip: a note each time? Then pin 1 clipped to a spoon, with someone else holding GND.
- [ ] **Hack it:** does a second magnet held against the door sensor keep the tick while the lid opens?
- [ ] **The alarm** ([Steps 1 and 2](tutorials/w2_remote_alarm.md)): the skull, 4 red flashes with the siren's two notes. Is the strip steady while the notes play, and is 2 flashes a second comfortable to look at?
- [ ] **Joined** ([Step 3](tutorials/w2_remote_alarm.md#step-3-join-them-by-radio)): open the box, and the alarm goes off, with the door sensor (the message in **on pin P2 released**). Across the room?
- **Not the foil pressure pad** (Today's last step, after the alarm is joined), **decided 29 December 2026:** it isn't tried before class, and neither are the doormat pad or the other ways to make an alarm. The door sensor is tested, so every pair has a sensor that works; if a pad doesn't, finding out why (with the club's multimeter) is part of the class.
- [ ] **The alarm on its battery pack:** does the strip still flash properly at brightness 40 without the USB cable? (The page says to carry it as far as its cable reaches.)
- [ ] **The tilt alarm** (Change it): the sensor micro:bit on its battery pack, on the box. Does picking it up set off **on shake**, and does a gentle lift get past it? Try **tilt left** and the others.
- [ ] **Two sensors at once** (Change it): two clips sharing GND, one from each side. Do both hold?
- [ ] **Blu Tack:** does it hold the door sensor and its magnet on a box and on a door, lined up?
- [ ] **At home, with fruit** ([the touch sensor's last section](tutorials/w2_fruit_piano.md#try-at-home-fruit)): the fruit thief alarm, a banana on foil. Does lifting it set off **on pin P1 released**? If not, it comes off the page.
- [ ] **Time it:** can a pair get from Start here to the joined alarm in 40 minutes? (The pressure pad comes after it, to minute 55.)

### Week 4's spy radio (written 29 December 2026: optional)
Every program runs in MakeCode's simulator (the code tests), two micro:bits and all. One thing only real micro:bits can say:
- [ ] **A whole message** ([its page](tutorials/w4_secret_message.md)): three numbers sent 200 ms apart. Does the other micro:bit scroll all three phrases, in order, or lose one while it's still scrolling? (If it loses them: a longer pause on the page.)

### Week 2's light strip, in Blocks
Tried in Blocks on 22 December 2026: it works. One lesson, now on every page that uses the strip blocks: **set strip** must be the first block in **on start**, or the other strip blocks show errors (and a real micro:bit shows 989).

![Testing a strip: a JST lead plugged onto the whole strip's input plug, its wires' ends stripped bare, and crocodile clips from pin 1 to the middle wire (green, data), 3V to the red wire (power) and GND to the white wire.](diagrams/strip_test.png)
- [x] **The [light strip guide](christmas_lights.md)'s Blocks** (done 22 December 2026): Wiring it up, then Step 1 (the whole strip red), Step 2 (a rainbow), Step 3 (twinkle, candy cane, fill up) and Step 4 (switch patterns with the buttons). Do they all work as the guide says, at brightness 40?

### Radio and the strip, with both micro:bits
- [x] **A remote control** (now in [Week 2's More](week_2.md#more)): A on one micro:bit sends 1, the other's strip goes red.
- [x] **Lights that hear a message** (now in [Week 2's More](week_2.md#more)): the strip flashes when a message arrives.
- [x] **A long-distance piano:** tap the fruit, the note plays on the other micro:bit.

### The breadboard stretches (written 30 December 2026)
More in Weeks 2, 3 and 5: only if the parts are out. On the club's two breadboards and breakouts (given by Kuro; the pages are drawn for Kitronik's 5609: one is a 5609, the other is a breakout that plugs straight into a breadboard, with its own fold-out on each page: try each build on both, and check the second one's pin names run the way its pictures show, 3V in column 2 on the f side), with Python Hackers' test kit. The code passes in the editors; none of this is tried on real parts.
- [ ] **[The colour knob](tutorials/w3_colour_knob.md)** (Week 3; the knobs are here, the LEDs and resistors come from Kitronik): do the knob's legs fit f19, f21 and f23, and is the middle leg the one that changes? The bar graph in Blocks, then red to blue on pins 13 and 15. Are the Blocks steps' block names right (**analog read pin**, **analog write pin**, **plot bar graph**)?
- [ ] **[The motion sensor](tutorials/w2_motion_sensor.md)** (Week 2): the pin order on ours (the page says VCC, OUT, GND), does it work on 3V, how long it takes to settle, and how long it stays on after someone moves. **digital read pin P8** in a **forever**: does the alarm go off once for each movement, with the 2-second pause?
- [ ] **[The tiny screen](tutorials/w5_tiny_screen.md)** (Week 5): the pin order on ours (the page says GND, VCC, SCL, SDA), a name in big letters, and the knob's graph: is it fast enough to watch, one `oled.show()` for every dot?

## Session 2: at home: Week 5 on a real micro:bit
**You need:** a micro:bit V2, a USB data cable, a laptop with Chrome or Edge, one light strip with its JST lead and 4 crocodile leads, and your speaker or a headset if you have one. Kuro learnt the editor on Python Hackers' robot (22 December 2026), so this is just the gadgets.
- [x] **Send to micro:bit, the first time** (done on Python Hackers' robot, 22 December 2026) ([Week 5's Send it](week_5.md#send-it-to-your-microbit)): it puts MicroPython on, so it's slow. Does pairing work as the page says? Then send again: quicker?
- [x] **The talking** (works on a real micro:bit, 22 December 2026) ([Start here](week_5.md)): loud enough to hear in a classroom? Near your ear? With headphones or your speaker on crocodile clips?
- [x] **[The light strip, in Python](tutorials/w5_light_strip.md)** (flashes red and blue, 22 December 2026), on crocodile clips, sent from python.microbit.org: does it light as the page says?
- [x] **[Four sounds at once](tutorials/w5_techno.md)** (the Techno:bit tracker and its player were already used in class): make beats in the Techno:bit tracker's Beat maker and send them to the micro:bit. Do all four tracks play?

## Session 3: optional, at home: the treasure hunt, on two micro:bits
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

## Session 4: at the club: our rooms, for the treasure hunt
**You need:** 2 micro:bits with battery packs, after class on any Saturday before Week 6 (about 10 minutes).
- **Which rooms are ours** for the hunt is worked out on the day of Week 6, with the Club Manager or the school: it changes week to week, with other clubs using them.
- [ ] **Optional, a quick walk:** the beacon in the classroom, the detector (Steps 1 and 2) in each of our rooms. Does the strength still change from room to room on our floor? (Students do the real measuring in class.)

## Checked in the simulator instead
Code that only needs the editor is tested **automatically**, every week, by the [micro:bit code tests](../../TESTS.md#microbit-code-tests): every piece of Python on this course's pages (and an answer to each challenge) runs in the real MakeCode and python.microbit.org, headless, checking for red squiggles, that it flips to Blocks, and that it shows what the page says. So `range(4, -1, -1)`, the read-the-code answers, `2 ** 100`, the bug hunt's squiggles, the tests page's `AssertionError` and the rest need no micro:bit.

The editors' own buttons were checked once, headless, on 15 December 2026, and all work as the pages say:
- **Week 3:** Enter after a `:` pushes the next line in, and Backspace comes back out; typing `basic.` pops up the list (`show_number`, `show_leds`, `show_icon`...).
- **Week 4:** **set text list to array of** and **get value at** are in **Arrays** (under **Advanced**); Ctrl+H opens find and replace, with **Replace all**; the debugger as [its page](tutorials/w4_debugger.md) describes it: the bug button under the simulator, a red dot left of a line number, the green restart arrows, **Step over**, **Step into**, **Continue**, and **Variables** showing `x` in the loop and `roll` in the dice.
- **Week 5:** python.microbit.org opens on its **Home** page (**New project**, **My projects**, **Import**), then has **Reference**, **Ideas**, **API** and **Files** down the left, the simulator's ▶ and sensor sliders, **Show serial**, and a **Data log**.
- **Week 1:** all 14 MakeCode tutorials open.
