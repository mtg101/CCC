# Week 3 · micro:bits: Blocks to Python
## Guess the Python
Build some blocks, guess what their Python looks like, then flip and check. In MakeCode: https://makecode.microbit.org/ · Stuck on a name? The [cheat sheet](../cheatsheet.md).

![Flipping the switch: the dice's blocks turn into three lines of Python and back into the same blocks; then the 6 is changed to 20 in Blocks, and the Python shows 20 too.](../images/week_3/flip.gif)

Each of these is a few blocks. For each one:
1. Build it in **Blocks** (a **[New Project](https://makecode.microbit.org/)** each time: delete its empty **on start** and **forever** first, or they'll show up in the Python too).
2. **Guess** what the Python will look like. Tell your neighbour, or write it down.
3. Flip to **Python** with the switch at the top, and check. (If it says **JavaScript**, click the arrow ▾ next to it and pick **Python**.) Were you close?
4. Change the Python itself, by typing in it, to make it do something new. Flip back to Blocks: the blocks have changed too!

### 1. A heartbeat
**forever** → **show icon** (big heart), **pause** 500, **show icon** (small heart), **pause** 500.

![The blocks to build: forever: show icon big heart, pause 500, show icon small heart, pause 500.](../images/week_3/guess_1_heartbeat.png)

*Now change the Python:* make it beat faster.

### 2. A counter
First make a variable called `score`: in **Variables**, click **Make a Variable...**. Then: **on start** → **set** `score` **to** 0. **On button A pressed** → **change** `score` **by** 1, **show number** `score`.

![The blocks to build: on start: set score to 0. On button A pressed: change score by 1, show number score.](../images/week_3/guess_2_counter.png)

*Look for:* `score = 0`, `score += 1` and `global score`.
- `score = 0` makes a **variable**: a box called `score`, with 0 in it.
- `score += 1` means "add 1 to what's in `score`".
- `global score` is the odd one. MakeCode wrote it for you, and it means "the `score` inside this `def` is the same box as the one at the top". Without it, Python would think you meant a new box, just for inside the `def`.

*Now change the Python:* make B take one away. (Your B `def` needs its own `global score` too.)

### 3. Day or night
**on button A pressed** → **if** **light level** < 50, **show leds** (draw a moon), **else** **show leds** (draw a sun).

![The blocks to build: on button A pressed: if light level is less than 50, show leds with a moon, else show leds with a sun.](../images/week_3/guess_3_day_or_night.png)

*Look for:* where the `if` and `else` go, and what's indented. *Now change the Python:* change 50 to a different number. Test it on a real micro:bit by covering it, or in the simulator by dragging its light level up and down (it appears on the micro:bit when your code uses **light level**), then clicking **A**.

![The simulator showing a sun, with the light-level dial in its top-left corner at 128: drag it down to make it dark.](../images/week_3/light_level.png)

### 4. Do it again
**on button A pressed** → **repeat** 4 **times**: **play tone Middle C** for 1/4 beat, **rest** 1/4 beat.

![The blocks to build: on button A pressed: repeat 4 times: play tone Middle C for 1/4 beat until done, rest for 1/4 beat.](../images/week_3/guess_4_repeat.png)

*Look for:* `for index in range(4):`. *Now change the Python:* make it repeat 10 times.

### 5. Radio, from Week 2
**on start** → **radio set group** (your number from Week 2, or ask an assistant for one). **On button A pressed** → **radio send number** 1. **On radio received** receivedNumber → **show number** receivedNumber.

![The blocks to build: on start: radio set group 1. On button A pressed: radio send number 1. On radio received receivedNumber: show number receivedNumber.](../images/week_3/guess_5_radio.png)

*Look for:* `receivedNumber` *inside the brackets* of the `def` line. That's how the number that arrived gets handed in. (To test it, the simulator shows a second micro:bit: click **A** on one, and the other shows 1.) *Now change the Python:* send a 2 from button B.

### 6. Your own
Anything you made in Weeks 1 or 2. Open it and flip it: it's under **My Projects** on MakeCode's home page (on the laptop you used), or type its **Share link** into the browser, then click **Edit**. Or build a favourite again: it's quick the second time.

---

Done? Go back to the tab with [Week 3's page](../week_3.md) for the next one.
