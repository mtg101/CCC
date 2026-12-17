# Testing on real micro:bits: micro:bits: Blocks to Python
Back to the [course plan](README.md). What still has to be tried on a real micro:bit V2 before the course runs. Nothing here has been tried yet. The kit was delivered by 15 December 2026, so sessions 1 and 2 can both be done now.

**Only what a real micro:bit can show** is here: sensors, sound, radio, the light strip and crocodile clips, and the laptops sending code across. Code that only needs the editor (does it compile, flip to Blocks, give the answer the page says) is tested automatically instead: see [the end of this page](#checked-in-the-simulator-instead).

**How to use it:** tick each box as you go, and jot what really happened next to anything that didn't match (a number, an error message, "too quiet"). Then hand the page back to Claude: each test names the page to change if it fails.

Three sessions, by what's on the table:
1. [At home: two micro:bits and a laptop](#session-1-at-home-two-microbits-and-a-laptop) (about 1½ hours). Can be done now.
2. [At home with the kit: the strip, clips and fruit](#session-2-at-home-with-the-kit-the-strip-clips-and-fruit) (about 1 hour). Can be done now.
3. [At the club: our floor, for the treasure hunt](#session-3-at-the-club-our-floor-for-the-treasure-hunt) (about 30 minutes): which rooms, and the real signal levels.

## Session 1: at home, two micro:bits and a laptop
**You need:** 2 micro:bit V2s, 2 battery packs with fresh batteries, a USB data cable, a laptop with Chrome or Edge, and a phone.

### Weeks 1 to 4, in MakeCode
Download each one ([the steps](../connecting.md)), then try it on battery where it moves.
- [ ] **Light** ([the tour](tutorials/w1_tour.md), Light Level Meter): do the bars drop when you cover it with your hand, in ordinary room light?
- [ ] **Sound:** does **on loud sound** go off for a clap but not for talking? Does the sound meter (**plot bar graph of sound level up to 255**) move for singing and whispering, or only for shouting?
- [ ] **Touch:** does **on logo pressed** go off for a light touch on the gold logo? (Pet Hamster too.)
- [ ] **Shake:** the dice and Coin Flipper: does a gentle shake do it, or does it take a hard one (students will bash it)?
- [ ] **Tilt:** Heads Guess: does tilting forward and back from your forehead work?
- [ ] **On battery:** Hot Potato and Step Counter (in a sock, walk round the room: does it count steps roughly right?).
- [ ] **Radio:** Micro Chat between the two micro:bits, on one group number. Then change one's group: do the messages stop?
- [ ] **A sound when a message arrives** (the tour's step 6): loud enough to hear across a room?
- [ ] **Week 3's dice** on the micro:bit, after flipping to Python and back: still works?
- [ ] **Week 4's `answers[3]`** on a 3-item list ([Week 4](week_4.md)'s Start here): what does the **real** micro:bit show (an error code, a sad face, nothing)? The handout asks students "what happens with 3?", so the answer has to be one we can explain.

### Week 5, in python.microbit.org
- [ ] **The first Send to micro:bit** ([Week 5](week_5.md#send-it-to-your-microbit)): how long does putting MicroPython on take? Then a second send: quick?
- [ ] **Talking:** `speech.say("Hello! I am a micro:bit")`. Can you make out the words? Is it loud enough at arm's length, and held near your ear? (If it's too quiet for a class, Week 5's Start here needs a warning, or a different first program.)
- [ ] **The talking 8-ball** ([tutorial](tutorials/w5_talking_8ball.md)): does a shake set it off every time? Does it ever say two answers from one shake?
- [ ] **An error on the lights** ([When it goes wrong](tutorials/w5_when_it_goes_wrong.md)): misspell `answers` as `anwsers`, send it, shake. Does it scroll something like `line 12 NameError`? Write down what it really scrolls, and check the line number is the misspelt line.
- [ ] **`print` on a real micro:bit:** the same page's three `print` lines. Cable in, **Show serial**, shake: do the `Shaken! Picked: ...` lines arrive?
- [ ] **The data log** ([tutorial](tutorials/w5_data_log.md)): send it, leave it on battery for 2 minutes (so about 12 readings), plug it in. Is there a **MY_DATA** file on the **MICROBIT** drive? Does it open in the browser with a table and a graph? Then `log.delete()`: is the log empty afterwards?
- [ ] **Make it sing** ([tutorial](tutorials/w5_sing.md)): `music.play(music.NYAN)`, the note list, and `speech.sing("#115DOWWWW")`. Does the sung word sound like singing?
- [ ] **Challenges** ([page](tutorials/w5_challenges.md)): the talking thermometer (is the temperature about right, or a few degrees high from the micro:bit's own warmth? Is 18 a good "brr" line?); the tilt theremin (`music.pitch(..., 50)` in a loop: smooth, or choppy? Does the `playing` switch on B really silence it?); the talking maths quiz.
- [ ] **Techno** ([tutorial](tutorials/w5_techno.md)): in the [Techno:bit tracker](https://mtg101.github.io/Techno-bit/tracker/), **New**, a few drum and bass notes, **Send to micro:bit**: does it play, does **B** stop it, and does it play on battery after unplugging? Then **Share…**: does your phone read the QR code off your laptop's screen, play the song, and send the link on?

### Week 6, the radio treasure hunt, at home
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
- [ ] **Tests** ([tutorial](tutorials/w6_tests.md)): with the `assert` lines, does `All tests passed` show in **Show serial**? With the `9` changed to `8`, does the micro:bit scroll an `AssertionError` with the failing test's line number? (Write down what it scrolls.)
- [ ] **Not on a micro:bit:** watch the two Khan Academy videos the tests page links ([Unit testing](https://www.youtube.com/watch?v=3OmfTIf-SOU), [Debugging with test cases](https://www.youtube.com/watch?v=eNmRjbVIZ0s)): do they suit our students?

## Session 2: at home with the kit: the strip, clips and fruit
**You need:** the same as session 1, plus **one** light strip (still whole), 3 male-to-male jumper wires, 7 crocodile leads, a banana, 2 easy peelers, a soft pencil (2B or darker) and paper, a spoon and some foil, your speaker on its aux lead, and one of the club's headsets if you can get one.

### The strip, before cutting the other 6

![Testing a whole strip: the converter that came with it plugs into the strip's input end, male-to-male jumper wires push into the converter's Grove plug, and crocodile clips join them to pin 0 (data), 3V (power) and GND.](diagrams/strip_test.png)

- [x] **The plug** (17 December 2026): the Grove cables we bought don't fit (two plugs), but male-to-male jumper wires pushed into the strip's own converter work. Are the converter's colours **yellow** data, **red** power, **black** GND, with a **white** one spare? (Every diagram and page says yellow, red, black.)
- [ ] **The clips:** do the crocodile clips grip the jumper wires without slipping off?
- [ ] **Light it** ([light strip guide](christmas_lights.md#step-1-light-it-up) Step 1, in MakeCode): pin 0 to yellow, 3V to red, GND to black, brightness 40. Red? (If green, the colour order is wrong: which format works?)
- [ ] **All 30 lights at brightness 40** on the micro:bit's 3V: does the micro:bit restart, or do the far lights go dim or odd colours? Then cut 8 off (do the cut marks show through the coating?) and try the 8.
- [ ] **A resistor?** Any flicker or a dead first light without one? If so, try a 220 Ω from Python Hackers' pack in the yellow lead.
- [ ] **Step 2, the rainbow chase:** smooth?
- [ ] **The Python** ([Week 5's strip page](tutorials/w5_light_strip.md)): `neopixel.NeoPixel(pin0, 8)` and the `fill` program: red, then blue?

### Week 2's fruit piano and clips
- [ ] **The fruit piano** ([tutorial](tutorials/w2_fruit_piano.md)): GND to an easy peeler held in one hand, pin 1 to the banana, pin 2 to the other easy peeler. Do the clips hold when they bite the peel? Does tapping each fruit play its note, every time? Does letting go of the GND orange stop it? Does the logo's note play?
- [ ] **A human chain** ([More with clips](tutorials/w2_more_with_clips.md)): only one of you at home, so skip unless someone can hold hands with you.
- [ ] **What conducts?** The spoon and foil (should work), paper and a plastic ruler (shouldn't). Then the **pencil line**: does a thick 2B line set off pin 1? (If not, the pencil comes off the page and out of [KIT.md](KIT.md).)
- [ ] **Sound on crocodile clips:** pin 0 to the plug's tip, GND to the part nearest the cable. Your speaker: loud? The headset: loud or quiet (hold it away from your ears first), and does GND need the next part along? Then **set built-in speaker OFF**: only the clips play?
- [ ] **Sound and the strip together:** a tune while the strip's lit. Does the strip flicker or go wrong colours? If so, does **set audio pin enabled false** (in MakeCode) and `pin=None` (in MicroPython) fix it? (If it flickers, the fix goes on Week 2's handout.)

### Radio and the strip, with both micro:bits
- [ ] **A remote control** ([Week 2's Today](week_2.md#today), step 3): A on one micro:bit sends 1, the other's strip goes red.
- [ ] **A long-distance piano:** tap the fruit, the note plays on the other micro:bit.
- [ ] **Steer a light** ([More with radio](tutorials/w2_more_with_radio.md)): tilt sends **acceleration (mg) x**; the other side **map**s -1023 to 1023 onto 0 to 7, **round**s it, and lights that one. Does the light move smoothly from end to end?
- [ ] **A sound meter on the strip** ([Week 5's challenge 5](tutorials/w5_challenges.md)): `microphone.sound_level() // 32` lights. Do singing and clapping light most of the strip, or only shouting?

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
