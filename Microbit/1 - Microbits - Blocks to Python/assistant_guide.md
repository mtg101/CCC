# micro:bits: Blocks to Python: Assistant's Guide
Back to the [course summary](README.md) (students' and families' page too) · The [cheat sheet](cheatsheet.md) (blocks, MakeCode Python and MicroPython side by side, and the common error messages)

**Assistants:** read [Helping in class](#helping-in-class) once, and this week's card before each class: a few minutes each. **The teacher:** the planning is in [For the teacher](#for-the-teacher). It's written for our club (Catford Coding Club, with Kuro teaching): running it yourself, or at another club? See [Running it yourself](#running-it-yourself).

**The course in one line:** Weeks 1 and 2 in MakeCode Blocks (the micro:bit's sensors, radio, then things on crocodile clips), Weeks 3 and 4 flip the blocks to Python in MakeCode, Weeks 5 and 6 are real Python (MicroPython, on python.microbit.org), ending with a radio treasure hunt.

# Helping in class
**How every class runs:**
- **As students arrive** (over 10 minutes or more): "Grab a seat and a micro:bit, open this week's page (it's on the TV), do Start here." Late arrivals do the same, whenever they get here. (Not every week has a Start here heading: a week told as a story, like Week 4, starts at its Part 1, where the first step is on the page.)
- **First 10 minutes:** go round and make sure everyone gets Start here working, in the simulator, then on a real micro:bit.
- **Most of the hour:** the page's **Today** list (a good hour), then **More** for anyone who finishes. Nobody's expected to finish More.
- **Last 5 minutes:** leave something running to show their family at pickup, and take the code home: **Share** in MakeCode (Weeks 1 to 4), or the [take-your-code-home page](https://mtg101.github.io/CCC/code) (Weeks 5 and 6). Both are in [Keeping your projects](../saving.md). Weeks 2 and 5: clips and strips back in the bags.

**Before your first class** (an hour or so, once):
- **New to Python?** In MakeCode's simulator, do Week 3's [type one yourself and bug hunt](week_3.md). Then, in python.microbit.org, Week 5's [What's different](tutorials/w5_whats_different.md) and [When it goes wrong](tutorials/w5_when_it_goes_wrong.md). And the night before each of Weeks 4 to 6, type that week's main programs yourself: it's the quickest way to know where students get stuck.
- **New to micro:bits?** Pair one and download to it ([Connecting your micro:bit](../connecting.md)). Flip Week 3's dice from Blocks to Python and back. Clip a light strip on ([the light strip guide](christmas_lights.md)). Send a program from python.microbit.org once, and open its **Show serial**.

**How to help:**
- **Let them drive.** Hands off their mouse and keyboard: point and ask questions. "What are you trying to do? What happens instead?"
- **"I'm done!"** Ask a change it question first: "What if you change *that number*? Guess first." "Can it happen on a different button?" "What would make it a game?" "What does that line do? What if you delete it?"
- **Predict first:** before a student runs something, ask for their guess out loud. A wrong guess is where the learning is.
- **Your turn** (one task a week, Weeks 3 to 6, with no code given): don't type it for them. Point at the hint, and ask which earlier program does something like it. This week's card says what a good answer looks like.
- **Struggling with Python?** Some students won't be ready to type Python. **Blocks is always allowed:** never insist on typing. Weeks 3 to 6 each have a **Struggling with Python?** section on the handout, and Weeks 5 and 6 a Blocks page of their own ([Week 5 in Blocks](tutorials/w5_blocks.md), [the treasure hunt in Blocks](tutorials/w6_blocks.md)).
- **Watch for the quiet ones**, who never ask: go over and ask what they're making.
- **Done everything?** Ask (never tell) them to help someone stuck, by the same rule: the other student drives.
- **Make it work for everyone:** name things by place as well as colour (the strip's middle wire, for colour-blind students); offer "you aim, I squeeze" with crocodile clips.
- **A student with their own idea** (every week's More ends "Your own idea?"): get them to say it as "when ___, then ___", and to type the first small step themselves. The kit they can use is this week's bags, the door sensors and the battery packs. The robot, the screens and the breadboard are Kuro's own: ask him first. If the idea's beyond you, pass them to an assistant who codes: this, and More, are where a coder is most use.
- **"Ask if the club's kit has..."** (in More, Weeks 2 to 5): four builds on a breadboard, each with its own page: [a motion sensor for the alarm](tutorials/w2_motion_sensor.md) (Week 2, Blocks), [a knob that mixes colours](tutorials/w3_colour_knob.md) (Week 3, Blocks then Python), [spy on a remote control](tutorials/w4_spy_on_a_remote.md) (Week 4, Blocks then Python, with an extension to add; one pair at a time: there's one light strip remote, and the robot's; **check the receiver's three wires before its micro:bit gets power**) and [a tiny screen](tutorials/w5_tiny_screen.md) (Week 5, Python, with a starter project to import first: the hardest of the four). The parts are what's left of micro:bit to Pico's test kit, and the club has two breadboards for them, each with a breakout board the micro:bit plugs into (given by Kuro), so it's for two pairs at most. Both match the pages' pictures: a black breakout board with a row of metal pins, and a breadboard beside it (two loose pieces: there's no plate holding them together, so keep them side by side on the table). Each set has its own wires, of three kinds: from a breakout pin to a hole takes one with a socket on one end and a pin on the other; hole to hole, a pin on both ends. It's for pairs who've finished Today. Say yes only if the teacher has the breadboards and the parts out. The code is tested in the editors; the circuits aren't tried on real parts yet ([device_tests.md](device_tests.md#the-breadboard-stretches-written-30-december-2026)). Stuck? Check each wire against the page's picture, one at a time, then pass them to an assistant who codes. Parts and breadboards come back to you at the end.
- **Can't fix it?** Ask another assistant, then the teacher.

**Our ways:**
- **Pairs weeks (2, 4 and 6):** agree the plan and the test, one builds and the other tests, then swap. Stuck? Talk to each other first. An odd one out joins a pair as a three.
- **Finished code pages** (in each page's Before you go) are for missed classes and home. In class, steer a student who's pasting back to typing.
- **A note on words:** two small habits that save awkward moments.
  - **Say "they" about a student**, or just use their name: it's easy to guess wrong from hair or clothes, and "they" is never wrong.
  - **Say "your family"**, not "your mum and dad": students get picked up by grandparents, one parent, carers or big brothers and sisters, or live in two homes, and "your family" fits them all.
  - These are habits, not rules: if "ask your mum" slips out, don't worry, just carry on.

## It's not working checklist
- **Won't download or send?** Is it Chrome or Edge? Is the USB cable a *data* cable (charge-only ones look the same: swap it)? Close other tabs using the micro:bit: only one page can hold it. Still not? Download (or **Save**), and drag the file onto the **MICROBIT** drive. Pairing step by step: [connecting.md](../connecting.md). The first send from python.microbit.org is slow (it puts MicroPython on).
- **The micro:bit does the old thing?** It needs downloading again: the simulator updates by itself, the micro:bit doesn't.
- **On batteries?** Pack switched on, batteries not flat.
- **Radio:** both on the **same group number**, and nobody else on it.
- **Light strip:** **pin 1** on the middle (**green**) wire, **3V** on **red**, **GND** on **white**, each clip gripping bare wire firmly (a loose clip shows only red). Errors, or a sad face and **989**: **set strip** must be the first block in **on start**. Flickers with sound: it's on pin 0, so move it to pin 1. Keeps restarting: lower the brightness.
- **Touch sensor silent:** they must hold the GND clip's metal while touching pin 1's. Still silent? The tutorial's [Nothing plays?](tutorials/w2_fruit_piano.md#nothing-plays).
- **Python error:** read the red squiggle (Weeks 3 and 4) or open **Show serial** under the simulator (Weeks 5 and 6). Usually an indent, a missing `:` or bracket, or a capital letter. The cheat sheet's [When it goes wrong](cheatsheet.md#when-it-goes-wrong) explains the common messages.
- **Screen too small?** **Ctrl** and **-** zooms out (**Ctrl** and **0** puts it back). Laptop running low: one of the club's USB-C chargers.

**Still stuck, and it might be a lead, a clip or a battery?** The club's multimeter says which: [the multimeter: find out why it isn't working](multimeter.md). Only on our kit, never anything plugged into the wall.

# Week by week
Today is the core; More is for anyone who finishes. The answers are in a fold-out at the end of each card for Weeks 3 to 6.

## Week 1: Hello micro:bit
- **Today:** Start here (a flashing heart), then the tour of MakeCode's own tutorials, or, for students who came to December's one-off micro:bit class, straight to **Invent a machine**. Games in More.
- **Set up:** the demos running as students arrive (the teacher shows them for 2 minutes, once most are in). If Kuro's robot is there, it follows its road in a corner: no explaining and no code today, just one line, "in six weeks you'll be able to read the program that's driving it" (its page, for Week 6: [The robot: how it works](tutorials/w6_the_robot.md)). Radio group numbers on sticky notes, one for each two neighbours ([which numbers](#radio-group-numbers)).
- **Watch for:** everyone downloads *something* today. Hot Potato and Step Counter need battery packs: "pass it gently". Smiley Buttons has no sounds (the page says so).
- **Ask:** for Invent a machine, "when ___ happens, and ___, then ___?"

## Week 2: Alarming! (pairs)
- **Today:** one project, a **remote alarm** (rewritten 29 December 2026). A radio message first, then two sensors on one micro:bit (a touch sensor, then a real door sensor), the alarm on the other (the light strip and a siren), then joining them by radio: **every pair should have a remote alarm by about minute 40**. Last, a second sensor for it: a pressure pad they make from folded card and foil (reordered 29 December 2026, so the alarm works before the craft step; the pad is Step 3 of the door sensor's page, and pairs come back to it). Pairs do every step together. A pair that never reaches the pad has still made a remote alarm, and a pair that gets half way has still built sensors that work. No fruit in class any more: the fruit piano is a try-at-home idea on the touch sensor's page.
- **Set up:** a group number per pair; a bag per pair (a light strip, 2 door sensors with magnets, 8 crocodile leads); a small box with a lid and a piece of card per pair; kitchen foil, masking tape, scissors and Blu Tack to share; a soft pencil and paper.
- **Watch for:**
  - Missing or strangers' messages: always the group number.
  - The foil pressure pad: foil folded three or four times (thin foil tears in a clip), no tape where the foils touch, and the clips on opposite sides so they can't touch each other. A tick all the time means the foils already touch: open the fold wider. Plain foil only: non-stick doesn't conduct.
  - **The pad isn't tried before class** (decided 29 December 2026), so some won't work first time, and that's fine: finding out why is the lesson. Bring the club's multimeter: on its beep (continuity) setting, touch a probe to each foil and press the pad. A beep means the pad's fine, so look at the clips and the code; no beep means the foils aren't meeting, or there's tape between them. Let the student hold the probes. [The multimeter's own page](multimeter.md) has the rest: its rules, a broken lead, a flat battery. A pair that's stuck carries on with the door sensor, which is tested.
  - **The two sensors work opposite ways round**, on purpose: the door sensor's alarm is **on pin P2 released** (it opens), the pad's is **on pin P2 pressed** (the foils touch). A pair whose alarm goes off when the box shuts, or when they let go of the pad, has the message in the wrong one (the pad's page has them find this out, then move it).
  - Two micro:bits, two projects: the commonest slip is downloading the alarm's code to the sensor micro:bit. And on the alarm, **set strip** must stay the first block in **on start**.
  - The door sensor's magnet must be close and side by side: the commonest "it doesn't work".
  - The strip: brightness 40 or less, and no flashing faster than about 3 a second.
  - Headphones or speaker on clips are optional: pin 0 to the tip, GND nearest the cable, away from ears for the first try, and wiped after.

## Week 3: Blocks Are Python Too
- **Today:** all on the week's page: flip the dice to Python, read it against the blocks, type a program in three goes, a bug hunt (7 bugs), variables, then functions (their own block, **roll**). **Everyone should reach variables:** Week 4 builds on them.
- **Watch for:**
  - The switch says **Blocks | JavaScript**? Pick **Python** from the arrow ▾ (once per laptop). `{ }` and `;` mean they're in JavaScript.
  - Flipping changes how it's shown, not the program ("a clock with hands, and a digital clock").
  - Typing is slow at first: fine. They hunt for `_` (Shift + minus) and `"` (Shift + 2); the popup list grabs Enter (Esc, then Enter); **Tab** (above Caps Lock) indents, Shift + Tab comes back out.
  - Indent errors, lots: that's the lesson. Python uses the spaces to know what's inside what.
  - `global`: the variable inside the `def` is the same box as the one outside. A missing `global` is the commonest bug in the pet.
- **Ask:** "What will the Python look like?" *before* they flip. After bug 7: "No squiggle, so is it right?"

<details><summary>Week 3 answers (click to expand)</summary>

- **Hungry pet:** deleting `global food` gives a squiggle under `food` ("used before its declaration"); `food = "3"` gives "types not compatible: number and string" (you can't add 1 to words).
- **Functions:** renaming `on_gesture_shake` in both places still works, in one place it doesn't: the name's a label the when line hands over. `roll()` with brackets runs it. (Calling one function from two events like `input.on_button_pressed(Button.A, roll)` turns grey in Blocks: call it inside each event instead.)
- **Your turn** (the pet project, after Step 5, shaking makes it dizzy): a new `def on_gesture_shake` with `global fun`, `if fun > 0:` taking 1 off, and `basic.show_icon(IconNames.SURPRISED)`, joined to the shake with an `input.on_gesture` line.
- **The pet project's Step 4:** "replace" means delete the old `show_mood` and `on_forever`, not add a second copy.
</details>

## Week 4: Secret Codes: Why Spies Type (pairs)
- **Today:** spies (rewritten 29 December 2026). What's a list, then a **codebook** by radio (one partner in Blocks, one in Python: their two micro:bits talk to each other), changing it (then swap), a whole message from a list and a loop, then **spy radio**: a cipher with a secret key, a **double cipher** (a fake key, real key add 5, that reads the same numbers as a different message that still makes sense, with the wrong place and time: in the codebook, every real phrase has a fake twin 5 places before it), and listening in on another pair to crack theirs. The handout tells it as one story in five parts, with no Start here, Today, warm up or big project (late arrivals start at Part 1, where the list is on the page): Alice and Bob share a codebook, Eve steals it, so they add a key (and only need a new key, not a new codebook, if she works it out), then Alice gets caught, so she needs a fake key to give up. Tell it that way on the TV. Not everyone reaches spy radio: that's fine. The 8-ball, the races, the debugger and Copy me are in More.
- **Set up:** a radio group number per pair, as in Week 2, and spare numbers for spy radio, when two pairs share one.
- **Watch for:**
  - Blocks against Python, **never partner against partner**: no timing each other. The point is how much changing things costs: one find and replace (**Ctrl+H**) against 7 blocks.
  - Before the codebook: has the pair tried `codebook[3]` on a 3-item list (it says **undefined**: the numbers start at 0)?
  - The wrong phrase arrives: the two codebooks aren't in the same order, or (in spy radio) the keys don't match. Nothing arrives: the group number.
  - **Alice, Bob and Eve** are cryptographers' real names for the sender, the receiver and the eavesdropper: use them.
  - Spy radio: only pairs who've agreed listen in on each other, and the listeners need the senders' codebook (the one on the page). The senders, "caught", give up the fake key. Cracking is trying keys 1, 2, 3... by hand: two keys make sense, and that's the point (which is real?).
  - **For families** has a family password and a "come and get me" word: worth a mention at pickup, but it's the Club Manager who writes to families.
  - The debugger (in More): the bug button under the simulator, click left of a line number for a red dot, then the green restart arrows above the code. Every pair should try it.
  - Copy me (in More): `check` needs `global position`; it's a memory game, not a speed one.
  - Missed Week 3's variables? The [hungry pet](tutorials/w3_hungry_pet.md)'s first part before the codebook.
- **End:** "When would you still use Blocks?" No wrong answers.

<details><summary>Week 4 answers (click to expand)</summary>

**The mission:**
- **Part 1, the list:** `codebook[1]` shows "No" (the numbers start at 0); `[0]` is "Yes", `[2]` is "Run!", and `[3]` shows `undefined`: there's nothing there, and nothing's broken.
- **Part 1, add 4 phrases:** the Blocks partner who hasn't changed **if code > 5** to 9 can only send phrases 0 to 5: the new ones can't be reached.
- **Part 2:** with the 10 phrases, `message = [2, 8, 9]` says "Meet at the library", "Tonight", "Trust nobody". New phrases go on **both** micro:bits because the one receiving looks the number up in its own copy.
- **Part 3, be Eve** (message 2, 8, 9 and key 3, so 5, 11, 12 on the radio): key 5 reads "Yes", "All clear", "Help!"; key 0 reads "Run!", `undefined`, `undefined`. A pair's own message gives other nonsense.
- **Part 3, flip to Blocks:** the key is one block, **set KEY to 3**, and one line in Python. Changing it is as quick in either: that's what a variable is for.
- **Part 4:** the fake key is the real key add 5. With key 3, `message = [5, 8, 9]` is 8, 11, 12 on the radio; key 8 reads it as "Meet at the park", "Tomorrow", "Bring a friend".
- **Part 5, "which one is real?":** you can't tell from the message: that's the point of a double cipher. A good answer: go to both places, or wait and see which key they use next time.
- **"Ask an assistant which" (programs that go partly grey in Blocks):** Caesar's cipher with letters; the 7 times table in Two races; the list of pictures in Loops and lists; Read the code 4; Challenges 3 and 6. Nothing in the mission. A grey block still runs: it just can't be shown as blocks.

**More:**
- **Read the code:** 10; 0, 1, 2; fish; 10; 25.
- **The debugger's two bugs:** `randint(0, 5)` (should be 1 to 6), and button **B** where it should be **A**.
- **Challenge 3:** without `if speed > 100`, pressing A again and again takes the pause to 0 and below.
- **Your turn** (end of loops and lists, names on B): a list in square brackets at the top, and an `on_button_pressed_b` with `for name in names:` and `basic.show_string(name)` pushed in under it.
</details>

## Week 5: Real Python
- **Today:** python.microbit.org: make it talk, what's different from MakeCode (a `while True:` loop that keeps checking, instead of "on button pressed"), a talking 8-ball, finding bugs with `print`, then **a talking adventure**, the week's big project (before the strip since 29 December 2026, so it gets a good 15 minutes and not the last 10), then the light strip with their own function, for whoever gets there.
- **Set up:** the strips and clips, one strip between two neighbours.
- **Watch for:**
  - **No events in MicroPython:** make sure everyone's typed the button program before the 8-ball, or its loop is a mystery.
  - Missing `from microbit import *` or `import speech` at the top.
  - MakeCode names (`basic.`, `IconNames`) give `NameError`: the [cheat sheet](cheatsheet.md#micropython-weeks-5-and-6-pythonmicrobitorg) translates them.
  - An error scrolls across the lights, slowly: **Show serial** shows it in full, with its line number.
  - "It doesn't work": "What's in that variable? Print it."
  - The adventure: `speech.say` needs words, so the gold needs `str(gold)`. Step 3 is a whole game: fine to stop there.
  - The Techno:bit tracker (More): use the **?fresh** link; the full Tracker is for home.

<details><summary>Week 5 answers (click to expand)</summary>

- **Misspelling `answers`** in the talking 8-ball stops it on line 11 with `NameError: name 'anwsers' isn't defined`.
- **Your turn** (end of the 8-ball: A and B say things): two `if button_..._was_pressed():` lines, each with a `speech.say(...)`, inside the **same** `while True:` loop. A second `while True:` is the commonest mistake: it never gets there.
- **The adventure:** `choose()` written twice at one choice waits for two presses: call it once, and keep the answer (`answer = choose()`).
- **Challenge 2 (the theremin's silence):** `if button_b.was_pressed(): playing = not playing` at the top of the loop, then `if playing:` before the `music.pitch` line.
</details>

## Week 6: Radio Treasure Hunt (pairs)
- **Today:** a beacon (beeps by radio), a detector (shows how strong the signal is), **measure** it around our rooms and tune it, then two pairs hunt each other's beacons.
- **Set up:** two micro:bits per pair, **both with battery packs**, and the pair's group number. The class board on the whiteboard (five places down the side, a column per pair). The 2 spares as a ready-made beacon and detector, lent only to a pair whose detector won't work when the hunt starts.
- **The rules** (on the handout): the teacher stops the room at about 15 minutes, before the first pair leaves to measure, and reads them aloud; then again, quickly, before the hunt. Whoever stays in the classroom notes each pair out and back. The rules: stay with your partner, stay on our floor, don't cross the bridge, only our rooms, walk. Beacons hidden where they can be seen if you look. Assistants wander round the rooms in use, and one stays in the classroom.
- **Watch for:**
  - **Nobody hunts** until their level goes up and down as they walk to and from their own beacon.
  - The simulator can't show distance: test on real micro:bits.
  - The first steps scroll the strength, slowly and behind: Step 4 fixes it.
  - `NEAR` closer to 0 than `FAR` (-46 and -100), or the levels count backwards.
  - A Blocks detector may not hear a Python beacon: Blocks pairs team up together. Only one Blocks pair? No pair rebuilds its beacon: each pair hides the other pair's beacon and hunts for its own. Have a Blocks beacon ready to lend as well, made before class on a spare micro:bit from [the Blocks page](tutorials/w6_blocks.md#step-1-your-beacon).
- **Call time** 10 minutes before the end: everyone back with both micro:bits, nothing left hidden.

<details><summary>Week 6 answers (click to expand)</summary>

- **`level_for(-73)`** with `NEAR` -46 and `FAR` -100 is 4 (`27 * 9 // 54`); changing `min(9` to `min(8` fails the `level_for(NEAR)` test first ([Tests](tutorials/w6_tests.md), in More).
- **Your turn** (the beacon's Step 2): 2 to 4 `Image`s of their own in the `beep` list, under half a second in all.
- **Radio messages are bytes:** `"beep"` arrives as `b'\x01\x00\x01beep'`; challenges that read it need `str(message[3:], "utf8")`.
- **The finished detector**, to check against: [Week 6's finished code](tutorials/w6_finished_code.md).
</details>

# For the teacher
Everything above, plus the planning.

## Before the course
At our club the kit's already in the cupboard; somewhere else, start with [BOM.md](BOM.md) about 4 weeks ahead.

**3 weeks before**
- **At most 12 students** (safeguarding rules): the kit is for 12, plus 2 spare micro:bits ([KIT.md](KIT.md)).
- **Check the kit**, and prepare the strips ([KIT.md](KIT.md#assistant-prep)).
- **Ask the Club Manager** (only the Club Manager contacts families: don't email them yourself):
  - to send families the [course page](README.md), by its short link, mtg101.github.io/CCC/mb-btp: no micro:bit needed at home (the simulator), no logins, and code goes home as a QR code, so a family's phone at pickup helps ([Keeping your projects](../saving.md));
  - about students' needs: epilepsy and flashing lights (the strips), hearing, colour vision, a quieter seat;
  - who buys replacement **AAA batteries**.
- **Assistants:** point them at [Before your first class](#helping-in-class): one list for those new to Python, one for those new to micro:bits.

**The week before Week 1:** click through every week's links on the club laptops (MakeCode moves tutorials), send the assistants this guide, make the radio group sticky notes ([which numbers](#radio-group-numbers)), and check the batteries.

**Before Weeks 2 and 5:** the strip bags packed and a strip checked. **Before Week 2:** foil, masking tape, scissors, Blu Tack, card for 7 pressure pads and 7 small boxes with lids ([KIT.md](KIT.md)): nothing to buy. **Before Week 6:** batteries again, and the 2 spares loaded with [the finished beacon and detector](tutorials/w6_finished_code.md). If a pair is likely to do Week 6 in Blocks, load one spare with [the Blocks beacon](tutorials/w6_blocks.md#step-1-your-beacon) instead of the Python one: a Blocks detector may not hear a Python beacon.

## Before each class
1. Take laptops with a full battery from the school's trolley (it can't come to the tables), log in, and open this week's page in Chrome or Edge.
2. Put the club's USB-C chargers out ([CUPBOARD.md](../../CUPBOARD.md#usb-c-power-supplies)).
3. Put the week's TV page on the big TV: `mtg101.github.io/CCC/mb-btp-N/tv` (N is the week).
4. The big TV is a touchscreen, but only when your laptop's screen is **mirrored** to it (**Windows key + P**, **Duplicate**), not extended.

## Timings (rough)
| Week | By about 10 minutes in | Then | Last 5 to 10 minutes |
|---|---|---|---|
| 1 | Start here | The tour or Invent a machine | Share |
| 2 | Radio Start here | Touch sensor by 15, door sensor by 22, the alarm's strip and siren by 33, joined by radio by 40, the pressure pad 40 to 55 | Unclip and bag up, Share |
| 3 | Start here | Read by 15, type by 30, bug hunt by 40, variables by 55; functions if there's time | Share |
| 4 | Part 1's list, on the page | Codebook by 20, the gate by 27, a whole message by 35, the cipher by 42 (Parts 1 to 3: a good hour, and the handout says so); then the double cipher and spy radio, for whoever gets there | The Blocks chat at 55, Share |
| 5 | Talking | What's different by 20, 8-ball by 28, bugs by 35, the adventure to 50, then the strip for whoever gets there | Unclip, take code home |
| 6 | The beacon | Detector by 20, measured and tuned by 35, hunting 35 to 50 | Back, the chat and the demo |

## Running it yourself
For a teacher who isn't Kuro, or another club. Everything students use is on the [KIT list](KIT.md), and every program on the pages is tested in the real editors every week.

**The teacher's jobs:** in Week 1, welcome everyone (toilets, the fire alarm, the silence signal) and pair students up for Weeks 2, 4 and 6. Every week, the TV page and an eye on the clock. **Stop the room** only for: Week 1's demo; Week 2's "only your own group number"; Weeks 2 and 5's unclipping; Week 4's Blocks chat; Week 6's rules (read aloud), call time, the chat and the demo; and taking code home, 5 minutes before the end, every week.

### Kuro's own kit, and what to use without it
None of it is needed for students' steps.

| Kuro's | Used for | Without it |
|---|---|---|
| The [Techno:bit](https://github.com/mtg101/Techno-bit) band | Week 1's demo | A strip running a rainbow, and a [tracker](https://mtg101.github.io/Techno-bit/tracker/?fresh) song on one micro:bit |
| A breadboard with a screen and strips | Week 1 and 6's demos | Leave it out, or show [micro:bit to Pico](../2%20-%20Microbits%20-%20Microbit%20to%20Pico/README.md)'s pictures |
| A speaker on an aux lead | Optional sound (Weeks 2 and 5) | The club's headphones, or nothing |
| A wire stripper | The strips' leads, once | Ours are done; another club: [KIT](KIT.md#assistant-prep) |
| A [Keyestudio robot](../2%20-%20Microbits%20-%20Microbit%20to%20Pico/robot/keyestudio_robot.md) | Week 1's demo (a glimpse) and Week 6's what's next demo | Show the pictures on [the robot's page](tutorials/w6_the_robot.md) |

### Our building, and yours
- **Week 6's rules are our club's** (our floor, not the bridge, our rooms). Somewhere else, agree with your venue where pairs may go, and change the Week 6 handout's rules to match. Only one room? Hide the beacons in it.
- **Check your own club's or school's safeguarding rules**, and follow them where they differ. Things to think about: how many adults, and where they stand; a tick list of pairs at the start and at call time; the fire alarm while pairs are out; telling families beforehand; a lone student joining a pair as a three, so no adult goes round alone with one student.
- **Laptops:** any with Chrome or Edge. **The TV:** any screen or projector. **The Club Manager:** whoever contacts families at your club.

### Radio group numbers
Use **11 to 17**, on sticky notes made once and kept with the kit: one for each two neighbours in Week 1 (Micro Chat), one per pair in Weeks 2 and 6. Not 0, 1 or 7: 0 is MakeCode's own, and the pages' examples use 1 and 7, so a pair that forgets to change it would pick up everyone else.

## Week 6: where, and the end
- **Where:** we have most of the second floor (the school's signs say "floor 2"). Students stay on it, don't cross the bridge over the entrance (other clubs' rooms), and only go into the rooms we've said are ours, worked out on the day and said out loud before the hunt. A pair out of sight for a few minutes is fine: they're trusted the way they are to go to the bathroom. With students in another room, keep the door open.
- **Measuring:** pairs add their numbers to the class board. Ask: are they the same? Why not? (Walls, people, which way it faces, batteries.)
- **Last few minutes:** a 2-minute chat on [how real programmers work](tutorials/w6_how_programmers_work.md) ("which of these did you do?": all of them), then the what's next demo, then [christmas_lights.md](christmas_lights.md) for anyone getting a micro:bit as a present.

### The what's next demo
2 minutes, by Kuro (no robot? see [Kuro's own kit](#kuros-own-kit-and-what-to-use-without-it)). In a corner before class: Kuro's breadboard, and [the robot](../2%20-%20Microbits%20-%20Microbit%20to%20Pico/robot/keyestudio_robot.md) on its track sheet (or black tape on white paper), with two micro:bits labelled **Road** ([line_follower.py](../2%20-%20Microbits%20-%20Microbit%20to%20Pico/robot/line_follower.py)) and **Pet** ([stop_before_hand.py](../2%20-%20Microbits%20-%20Microbit%20to%20Pico/robot/stop_before_hand.py)). **A** starts each, **B** (or the remote's **OK**) stops it.
- **Road:** it follows the tape. "Two eyes underneath that only know black or not black: an `if` in a loop, like your code."
- **Pet:** hold out your hand: it creeps up, stops short, backs off. "It squeaks too high for us to hear, and times the echo, like a bat."
- **The page for it:** [The robot: how it works](tutorials/w6_the_robot.md) (in Week 6's More) has both programs, cut down to their heart and explained a few lines at a time: use it whenever the robot's shown, and point curious students at it.
- **Then:** students who've finished everything can try it themselves, from that page's **Try it** (your own setup notes are [the robot guide](../2%20-%20Microbits%20-%20Microbit%20to%20Pico/robot/keyestudio_robot.md)). Don't promise a robot course: none is planned (Python Hackers' robot weeks were parked on 1 January 2027, and its follow-on, [micro:bit to Pico](../2%20-%20Microbits%20-%20Microbit%20to%20Pico/README.md), has no robots and is on hold until this course has run at least twice). Where to get one: the [course page](README.md#keep-going-at-home).

## Background
- **Why it's built this way:** on [Scratch 2026-11's learnings](../../Scratch%202026-11/learnings.md), above all [the one-off micro:bit class](../../Scratch%202026-11/learnings.md#microbits-class-5-12-december-they-loved-it-and-raced-through-it), where students raced through a page of tutorials in an hour. So: something lights up in the first 5 minutes, short pages with more than anyone can finish, the same shape every week, and Start here on the page for late arrivals.
- **Two kinds of Python:** MakeCode's Python (Weeks 3 and 4) maps exactly onto blocks (`basic.show_string("Hi")`). MicroPython (Weeks 5 and 6) is the Python used everywhere (`display.scroll("Hi")`): no events (a `while True:` loop that keeps checking), imports at the top, and different names. Different libraries name things differently, and you can look them up. We end in MicroPython because it carries on into the club's Python course on Raspberry Pis.
- **No logins** (decided 13 December 2026): nobody signs in on the club's laptops. Code goes home by MakeCode's **Share** (a QR code or a link on paper) or our [take-your-code-home page](https://mtg101.github.io/CCC/code) (the code is packed in the link: nothing's uploaded), and tracker songs by their own **Share…**. All in [Keeping your projects](../saving.md).
- **At the end of the course:** their own micro:bit, on the [course page](README.md#keep-going-at-home); the simulator is free without one.
