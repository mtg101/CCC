# Microbit Blocks to Python: session plans, micro:bit only
> **Work in progress.** A first draft: the code samples haven't been tested yet (see [PLAN.md](../../PLAN.md)).

For helpers. This is the **micro:bit only** version of the course: it needs just laptops, micro:bits and cables. Got the breadboard kit and OLED screens? Use [sessions_kit.md](sessions_kit.md) instead: the same Python, with a screen and LEDs on a breadboard. This page is also the fallback for anyone in a kit class whose kit won't work that day.

Students use [handout.md](handout.md). Course overview and the weekly routine are in [README.md](README.md).

Every session follows the same shape: **Goal** (fast feedback, everyone), **Change It** (understand it, find the line and change it), **Stretch** (get creative). Intros are one or two sentences, because people arrive in a trickle.

Code here is MakeCode Python unless it says otherwise. If the editor writes something slightly different from what's here, trust the editor: MakeCode updates its Python now and then.

---

## Week 1: Same Code, Three Languages

### Say this as people arrive
"You've made things with blocks. Today we're going to find out that blocks have been secretly writing code for you the whole time."

### Goal: build a shake dice in blocks, then flip it
1. New project in MakeCode. Build the dice: `on shake` → `show number (pick random 1 to 6)`. Test it in the simulator (click the SHAKE button on the simulated micro:bit).
2. Click the **JavaScript** switch at the top, then use its little dropdown arrow to pick **Python**. You get:

```python
def on_gesture_shake():
    basic.show_number(randint(1, 6))
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

3. Download to a real micro:bit and shake it.

### Change It
- Change `6` to `20`. Flip back to **Blocks**. What happened to the blocks?
- Change `SHAKE` to `LOGO_UP` (hint: delete `SHAKE` and type a dot after `Gesture` to see the choices). How do you roll the dice now?
- Now flip to **JavaScript**. Which bits look the same as Python? Which bits are different?

```javascript
input.onGesture(Gesture.Shake, function () {
    basic.showNumber(randint(1, 6))
})
```

This is the point to make to each student (or table) as they get here, rather than stopping the room: **it's the same program three times.** Blocks, Python and JavaScript are just different ways of writing the same instructions. Programmers pick whichever one fits the job.

### Spot the block game
Pairs: one person builds 3 or 4 blocks without showing the other, flips to Python, and the other person has to say what the code does before flipping back to check.

### Stretch
- Add `on button A pressed` → `show icon`. Flip to Python. Can you guess what the Python for button B would be *before* you build it?
- Make the dice show a picture for each number instead of a digit (`show leds`). What does that look like in Python? (It's a picture made of `#` and `.` characters, which is quite fun.)
- Peek at the JavaScript for everything you build. Same ideas, curly brackets instead of indents.

### Helper notes
- If someone can't find the Python option: it hides behind the dropdown arrow on the JavaScript button.
- Don't explain `def` yet. Just "this is the block, written in Python". Week 2 does `def` properly.
- Students who missed the intro course: the dice is the MakeCode Dice tutorial, https://makecode.microbit.org/#tutorial:/projects/dice, they can do that first and then flip.

---

## Week 2: Typing Is Coding

### Say this as people arrive
"Last week we read Python. This week we write it, and we're going to break it on purpose."

### Goal: a name badge written in Python first
1. New project. Switch straight to **Python** before adding any blocks.
2. Type this yourself (no copy and paste!):

```python
basic.show_string("Hello!")

def on_button_pressed_a():
    basic.show_icon(IconNames.HEART)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    basic.show_string("My name is Sam")
input.on_button_pressed(Button.B, on_button_pressed_b)
```

3. Flip to **Blocks** to check it matches what you'd expect. Download it and wear your badge.

Tips to show early:
- When you type `basic.` a list pops up. Arrow keys and Enter pick from it. That's how programmers remember thousands of names: they don't, the editor helps.
- You can **drag a block from the toolbox into the Python** and it types the code for you. Great when stuck.

### What's `def`?
`def` means "define": "here's a set of instructions called `on_button_pressed_a`". The next line tells the micro:bit "when button A is pressed, run those instructions". The indented lines are what's *inside* the block. **In Python, the indent is the block.**

### Bug hunt (Change It)
Break the code one way at a time and see what happens. Read the red squiggle or error message, then fix it.
- Delete the `:` at the end of a `def` line
- Remove the spaces in front of `basic.show_icon(...)`
- Change `Button.A` to `button.a`
- Delete one of the `"` quote marks
- Misspell `show_string` as `show_strng`

Then: what happens if you try to flip to Blocks while there's an error? (It won't let you, until you fix it.)

### Stretch
- Add `on button A+B pressed` (hint: `Button.AB`)
- Make your badge animate: several `show_icon` lines with `basic.pause(500)` between them
- Pair up: break each other's code with ONE bug, swap laptops, race to fix it

### Helper notes
- This is where us experienced devs earn our keep. Don't fix it for them: ask "what does the error say?" and "which line is it on?"
- Capitals matter (`Button.A`, `IconNames.HEART`). Spaces vs tabs: MakeCode handles it, but mixing very different indents can confuse things. Four spaces is the norm.
- Typing is slow for some students. That's fine. Dragging blocks into the text editor is not cheating.

---

## Week 3: Keeping Score

### Say this as people arrive
"Today the micro:bit remembers things and makes decisions. We're making a step counter."

### Goal: a step counter
Write it in Python (drag blocks in to help if you need):

```python
steps = 0

def on_gesture_shake():
    global steps
    steps += 1
    basic.show_number(steps)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

Test in the simulator, then download, put the micro:bit in a pocket or sock, and walk round the room.

### What's `global`?
`steps` lives outside the function. `global steps` says "I mean *that* steps, the one outside". Leave it out and see what happens! (MakeCode adds it for you when you go from blocks to Python, which is a clue it matters.)

### Change It
- Make button A reset `steps` to 0
- Make it count down from 100 instead (a "steps left to go" challenge)
- Show a trophy (`IconNames.YES`? something else?) when you reach 50

### Then: decisions with sensors
A thermometer that has opinions:

```python
def on_forever():
    temp = input.temperature()
    if temp < 18:
        basic.show_string("COLD")
    elif temp < 24:
        basic.show_icon(IconNames.HAPPY)
    else:
        basic.show_string("HOT")
    basic.pause(1000)
basic.forever(on_forever)
```

In the simulator, drag the thermometer slider to test each branch. Flip to blocks: `if` / `elif` / `else` becomes `if` / `else if` / `else`.

### Stretch
- Same idea with `input.light_level()` (0 to 255): a night light that turns on all the LEDs when it's dark
- A reaction game: show an icon after a random pause, count how fast someone presses A (`input.running_time()` gives milliseconds)
- Flip your thermometer to JavaScript. Where did `elif` go?

### Helper notes
- Common bug: `if temp < 18` with no colon, or `else` at the wrong indent
- `=` sets, `==` compares. If someone writes `if steps = 50:` it's a great moment to explain why
- The real micro:bit's temperature sensor reads the chip temperature, so it reads a bit warm. Worth a "why might that be?" chat

---

## Week 4: Loops Save Typing

### Say this as people arrive
"Today we find out why programmers like typing: one line of a loop can do the work of loads of blocks."

### Goal: an LED animation with a loop
Light up the middle row one LED at a time:

```python
for x in range(5):
    led.plot(x, 2)
    basic.pause(200)
```

Then flip to Blocks. Now try making it light up **every** LED, row by row, with a loop inside a loop:

```python
for y in range(5):
    for x in range(5):
        led.plot(x, y)
        basic.pause(100)
```

Try building that in blocks from scratch and compare how long it takes!

### Change It
- Make it go right to left (hint: `led.plot(4 - x, 2)`)
- Use `led.unplot` to make a single dot that moves across instead of a line
- Put it inside `basic.forever` so it never stops
- Make it fill the screen in columns instead of rows

### Then: lists make tunes
A list is lots of values in one variable. Notes are frequencies (262 is middle C):

```python
notes = [262, 294, 330, 349, 392, 440, 494, 523]

def on_button_pressed_a():
    for note in notes:
        music.play_tone(note, 300)
input.on_button_pressed(Button.A, on_button_pressed_a)
```

Change the list to write your own tune. Want it backwards? `notes.reverse()`.

### Stretch
- Traffic lights on the screen, like the intro course's [traffic lights without wires](../1%20-%20Microbit%20and%20Makecode%20Blocks/traffic_lights.md#no-kit-today-traffic-lights-without-wires): top row red, middle row amber, bottom row green. A loop lights a whole row (and `def` makes your own command: more on that in Week 5):

```python
def row_on(y):
    for x in range(5):
        led.plot(x, y)

def on_forever():
    basic.clear_screen()
    row_on(0)          # red
    basic.pause(3000)
    row_on(2)          # amber too
    basic.pause(1000)
    basic.clear_screen()
    row_on(4)          # green
    basic.pause(3000)
    basic.clear_screen()
    row_on(2)          # amber
    basic.pause(1000)
basic.forever(on_forever)
```

- Make a list of icons and loop through them for an animation
- `#` starts a comment: words for humans that the micro:bit ignores. Add comments to explain your code to your family.

### Helper notes
- `range(5)` gives 0, 1, 2, 3, 4. Off-by-one confusion is normal (and never goes away, ask any of us...)
- LED coordinates: x is across (0 left to 4 right), y is down (0 top to 4 bottom)
- If the music is silent on real micro:bits: V1 boards need a speaker/headphones on P0. V2 boards have a built-in speaker

---

## Week 5: Talking Micro:bits

### Say this as people arrive
"Find a partner and pick a radio group number between 1 and 255 that no one else is using. Today your micro:bits send each other messages."

Have a sheet of paper (or the whiteboard) where pairs write their group number, so groups don't clash.

### Goal: a two-way messenger, Python first
Both people in the pair write this (with their own group number):

```python
radio.set_group(7)

def on_button_pressed_a():
    radio.send_string("hi")
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_received_string(receivedString):
    basic.show_string(receivedString)
radio.on_received_string(on_received_string)
```

The simulator shows **two** micro:bits once you use radio, so you can test it before downloading. Then download to both real micro:bits.

### Functions with inputs
`on_received_string(receivedString)` is a function that is *given* something: the message. That's what the bit in brackets is. Write your own:

```python
def show_and_beep(message):
    basic.show_string(message)
    music.play_tone(880, 100)
```

Then use `show_and_beep(receivedString)` instead of `basic.show_string(receivedString)`.

### Change It
- Button B sends a different message
- Send a number instead with `radio.send_number` and `radio.on_received_number`. Turn it into a remote-control dice
- Make the receiver show an icon instead of scrolling text

### Stretch
- Rock, paper, scissors: shake to pick a random 0, 1 or 2, send it, show what *they* picked. Who won? (Each micro:bit needs to remember its own choice in a variable)
- Hot potato: a number gets sent back and forth, going down by 1 each time. Whoever's holding it at 0 loses
- Techno:bit (from the intro course) is all radio. Have a look at its code in Python: https://github.com/mtg101/Techno-bit

### Helper notes
- Clashing group numbers cause chaos (and some hilarity). The whiteboard list avoids it
- Common bug: `set_group` inside a button function instead of at the top, so it only gets set after pressing A
- Strings sent by radio are limited to about 19 characters

---

## Week 6: Real Python

### Say this as people arrive
"No blocks today! We're using the same Python that grown-up programmers use on the micro:bit. Open python.microbit.org."

### Goal: your shake dice again, in MicroPython
Same dice as week 1, but in the official micro:bit Python editor, https://python.microbit.org/:

```python
from microbit import *
import random

while True:
    if accelerometer.was_gesture('shake'):
        display.show(random.randint(1, 6))
    sleep(100)
```

Test it in the editor's simulator, then **Send to micro:bit**.

### Same ideas, different names
Put week 1's MakeCode Python next to this. What's the same? What's different?
- `from microbit import *` and `import random`: MicroPython makes you ask for things before you use them
- No `on_gesture` events. Instead a `while True:` loop that keeps checking. Same job, different style
- `display.show` instead of `basic.show_number`, `sleep` instead of `basic.pause`

This is a really useful lesson: **every library names things its own way.** Programmers look things up all the time. The cheat sheet's MicroPython section and the editor's **Reference** tab are where to look.

### Change It
- Button A shows a heart (`if button_a.was_pressed():` and `display.show(Image.HEART)`)
- Scroll your name with `display.scroll("...")`
- Rebuild your step counter from week 3 (no `global` needed in a `while` loop!)

### Then: make anything
Last half hour: pick something from the course and rebuild it in MicroPython, or invent your own. Ideas: the radio messenger (`import radio`, `radio.on()`, `radio.config(group=7)`, `radio.send(...)`, `radio.receive()`), the thermometer (`temperature()`), a tune (`import music`, `music.play(music.NYAN)`).

### Showing off
Last 5 minutes: families arrive, students show what they made. Hand the micro:bits over!

### Stretch, and what's next
- MicroPython on the micro:bit is very close to the Python you'd use on a laptop. Next steps at home: https://projects.raspberrypi.org/en/pathways (Python pathway) or https://microbit.org/projects/make-it-code-it/?filters=python
- Have a peek at how the same thing looks in a "real" laptop Python program. `print("Hello")` instead of `display.scroll("Hello")`

### Helper notes
- **Send to micro:bit** needs Chrome or Edge (WebUSB). Otherwise **Save** downloads a `.hex` to drag onto the MICROBIT drive
- First flash can take a while because it installs MicroPython onto the micro:bit
- `was_pressed()` vs `is_pressed()`: was = "has it been pressed since I last asked", is = "is it held down right now". Some students will hit this, it's a nice puzzle
- If it's the last session before a break, families will ask how to keep going: point them at the handout links. No account needed for either editor
