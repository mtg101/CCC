# Notes: OLED screen session plans, for a later Python Inventors course
> **Notes, not a course.** This was the "kit track" of Microbit Blocks to Python, written in December 2026: the same six weeks with an OLED screen on the breadboard. We dropped it there (Blocks to Python never uses kit, and the lessons never really used the screen). It's kept as a starting point for **Python Inventors**, the later course that adds Python to the breadboard (see [IDEAS.md](../IDEAS.md#python-inventors-python-on-the-breadboard)). Nothing here is tested: the code, the screen, the wiring or the timings.

What it assumed: the micro:bit Inventors breadboard kit (Kitronik 5609 breakout and breadboard), plus an OLED screen per kit, with pins 19 and 20 fitted onto each breakout without soldering (hammer headers: see the [BOM](../../Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/BOM.md#for-microbit-inventors-only-if-we-run-it-the-breadboard-kit)). The micro:bit only version became [Blocks to Python's session plans](../../Microbit/2%20-%20Microbit%20Blocks%20to%20Python/sessions.md).

Questions to answer with one real screen before using any of this (moved from PLAN.md):
- Does the MakeCode **simulator** show the OLED? Probably not, so "see it in the simulator first" fast feedback is lost.
- Does the **SSD1306_OLED** extension work with our screen, and does MakeCode's Python view give the names used here (`OLED.write_string_new_line` and so on)?
- How many lines of text fit before it runs off the bottom (Week 5's chat assumes 8)?
- MicroPython: do Kitronik's `ssd1306.py` and `ssd1306_text.py` work with our screen on python.microbit.org, and how fiddly is adding them to each project?
- How long does wiring the screen take in Week 1? Can kits stay wired up in their boxes between weeks?
- The screen's **pin order**: the diagram assumes GND, VCC, SCL, SDA.

The original plans follow, as written.

---

Every session follows the same shape: **Goal** (fast feedback, everyone), **Change It** (understand it, find the line and change it), **Stretch** (get creative). Intros are one or two sentences, because people arrive in a trickle.

Code here is MakeCode Python unless it says otherwise. If the editor writes something slightly different from what's here, trust the editor: MakeCode updates its Python now and then.

## Setting up the screen
Wire the screen to the breakout with 4 jumper wires (male-to-female, from the breakout's pins to the breadboard):

![Wiring diagram: the micro:bit in the Kitronik breakout. 0V to j24 (the screen's GND), 3V to j25 (VCC), pin 19 to j26 (SCL) and pin 20 to j27 (SDA). The screen's pins are in f24 to f27, with the screen lying over the bottom half of the breadboard.](../../Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/diagrams/oled.png)

**Read the labels on your screen first:** the pin order varies between makers, and GND and VCC swapped can break it. Leave the screen wired up in the kit's box between weeks, so it's ready next time.

Every new MakeCode project needs the screen's **extension**: click **Extensions** (in the ⚙ menu, or under the blocks list), search **oled** and pick **SSD1306_OLED**. An **OLED** drawer appears. Then start the program with:

```python
OLED.init(128, 64)
```

(That's the **initialize OLED with width 128 height 64** block, in **on start**.) The screen's handy blocks:

| Block | Python |
|---|---|
| show string "Hi" | `OLED.write_string_new_line("Hi")` |
| show number 5 | `OLED.write_num_new_line(5)` |
| show (without newline) string / number | `OLED.write_string("Hi")`, `OLED.write_num(5)` |
| clear OLED display | `OLED.clear()` |
| draw line / rectangle / circle | `OLED.draw_line(0, 0, 127, 63)`, `OLED.draw_rectangle(10, 10, 50, 40)`, `OLED.draw_circle(64, 32, 20)` |

The screen is 128 dots across (x: 0 to 127) and 64 down (y: 0 to 63). Text fills about 8 lines, then runs off the bottom: `OLED.clear()` starts again at the top.

---

## Week 1: Same Code, Three Languages

### Say this as people arrive
"You've made things with blocks. Today we're going to find out that blocks have been secretly writing code for you the whole time. And we're adding a proper screen."

### Goal: a shake dice on the screen, in blocks, then flip it
1. Wire up the screen and add the extension (see [Setting up the screen](#setting-up-the-screen)).
2. Build the dice in blocks: **on start** → **initialize OLED**; **on shake** → **clear OLED display**, **show string "You rolled"**, **show number (pick random 1 to 6)**.
3. Click the **JavaScript** switch at the top, then use its little dropdown arrow to pick **Python**. You get:

```python
OLED.init(128, 64)

def on_gesture_shake():
    OLED.clear()
    OLED.write_string_new_line("You rolled")
    OLED.write_num_new_line(randint(1, 6))
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

4. Download it to the micro:bit and shake the kit gently. Words *and* a number at once: that's the big screen's trick.

### Change It
- Change `6` to `20`. Flip back to **Blocks**. What happened to the blocks?
- Change `"You rolled"` to something of your own. How long can it be before it wraps onto the next line?
- Change `SHAKE` to `LOGO_UP` (hint: delete `SHAKE` and type a dot after `Gesture` to see the choices). How do you roll the dice now?
- Now flip to **JavaScript**. Which bits look the same as Python? Which bits are different?

```javascript
OLED.init(128, 64)
input.onGesture(Gesture.Shake, function () {
    OLED.clear()
    OLED.writeStringNewLine("You rolled")
    OLED.writeNumNewLine(randint(1, 6))
})
```

This is the point to make to each student (or table) as they get here, rather than stopping the room: **it's the same program three times.** Blocks, Python and JavaScript are just different ways of writing the same instructions. Programmers pick whichever one fits the job.

### Spot the block game
Pairs: one person builds 3 or 4 blocks without showing the other, flips to Python, and the other person has to say what the code does before flipping back to check.

### Stretch
- Add `on button A pressed` → **show string** with a message. Flip to Python. Can you guess what the Python for button B would be *before* you build it?
- Show the dice as dots, like a real dice: **draw filled circle** blocks, one per dot. Where do the dots go for a 1, a 2, a 3?
- Peek at the JavaScript for everything you build. Same ideas, curly brackets instead of indents.

### Helper notes
- Wiring the screen and adding the extension takes about 10 minutes the first time. Do it first, while people arrive.
- Nothing on the screen? Check the 4 wires against the diagram and the labels on the screen, and that **initialize OLED** is in **on start**.
- If someone can't find the Python option: it hides behind the dropdown arrow on the JavaScript button.
- Don't explain `def` yet. Just "this is the block, written in Python". Week 2 does `def` properly.
- Students who missed the intro course: the dice is the MakeCode Dice tutorial, https://makecode.microbit.org/#tutorial:/projects/dice, they can do that first and then add the screen.

---

## Week 2: Typing Is Coding

### Say this as people arrive
"Last week we read Python. This week we write it, and we're going to break it on purpose."

### Goal: a name badge written in Python first
1. New project. Add the screen's extension, then switch straight to **Python** before adding any blocks.
2. Type this yourself (no copy and paste!). The whole name fits on the screen at once:

```python
OLED.init(128, 64)
OLED.write_string_new_line("Hello!")
OLED.write_string_new_line("My name is Sam")

def on_button_pressed_a():
    OLED.clear()
    OLED.write_string_new_line("I like coding")
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    OLED.clear()
    OLED.write_string_new_line("Hello!")
    OLED.write_string_new_line("My name is Sam")
input.on_button_pressed(Button.B, on_button_pressed_b)
```

3. Flip to **Blocks** to check it matches what you'd expect. Download it.

Tips to show early:
- When you type `OLED.` a list pops up. Arrow keys and Enter pick from it. That's how programmers remember thousands of names: they don't, the editor helps.
- You can **drag a block from the toolbox into the Python** and it types the code for you. Great when stuck.

### What's `def`?
`def` means "define": "here's a set of instructions called `on_button_pressed_a`". The next line tells the micro:bit "when button A is pressed, run those instructions". The indented lines are what's *inside* the block. **In Python, the indent is the block.**

### Bug hunt (Change It)
Break the code one way at a time and see what happens. Read the red squiggle or error message, then fix it.
- Delete the `:` at the end of a `def` line
- Remove the spaces in front of `OLED.clear()`
- Change `Button.A` to `button.a`
- Delete one of the `"` quote marks
- Misspell `write_string_new_line` as `write_strng_new_line`
- Delete the `OLED.init(128, 64)` line. What happens on the real screen?

Then: what happens if you try to flip to Blocks while there's an error? (It won't let you, until you fix it.)

### Stretch
- Add `on button A+B pressed` (hint: `Button.AB`)
- Draw a frame round your name with `OLED.draw_rectangle(0, 0, 127, 63)`
- Make your badge animate: show one message, `basic.pause(1000)`, `OLED.clear()`, show the next
- Pair up: break each other's code with ONE bug, swap laptops, race to fix it

### Helper notes
- This is where us experienced devs earn our keep. Don't fix it for them: ask "what does the error say?" and "which line is it on?"
- Capitals matter (`Button.A`, `OLED`). Spaces vs tabs: MakeCode handles it, but mixing very different indents can confuse things. Four spaces is the norm.
- Typing is slow for some students. That's fine. Dragging blocks into the text editor is not cheating.
- New project, new extension: if the `OLED` lines are underlined in red, the extension hasn't been added to this project yet.

---

## Week 3: Keeping Score

### Say this as people arrive
"Today the micro:bit remembers things and makes decisions. We're making a step counter."

### Goal: a step counter
Write it in Python (drag blocks in to help if you need). The micro:bit stays on its breadboard, so shake the whole kit gently, or walk it carefully round the table:

```python
OLED.init(128, 64)
steps = 0

def on_gesture_shake():
    global steps
    steps += 1
    OLED.clear()
    OLED.write_string("Steps: ")
    OLED.write_num(steps)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

`write_string` and `write_num` (without "new line") keep the label and the number on the same line.

### What's `global`?
`steps` lives outside the function. `global steps` says "I mean *that* steps, the one outside". Leave it out and see what happens! (MakeCode adds it for you when you go from blocks to Python, which is a clue it matters.)

### Change It
- Make button A reset `steps` to 0
- Make it count down from 100 instead (a "steps left to go" challenge)
- Show "Well done!" on a second line when you reach 50

### Then: decisions with sensors
A thermometer that has opinions, showing the number *and* the opinion at the same time:

```python
OLED.init(128, 64)

def on_forever():
    temp = input.temperature()
    OLED.clear()
    OLED.write_string("Temperature: ")
    OLED.write_num(temp)
    OLED.new_line()
    if temp < 18:
        OLED.write_string_new_line("Brrr, cold!")
    elif temp < 24:
        OLED.write_string_new_line("Just right")
    else:
        OLED.write_string_new_line("Too hot!")
    basic.pause(1000)
basic.forever(on_forever)
```

Flip to blocks: `if` / `elif` / `else` becomes `if` / `else if` / `else`. To test each branch, change the numbers 18 and 24 so the room's temperature lands in a different one.

### Stretch
- Same idea with `input.light_level()` (0 to 255): show the light level as a number, and "Lights on!" when it's dark (cover the micro:bit with your hand)
- A reaction game: show "Wait..." then "GO!" after a random pause, and show how fast someone presses A, in milliseconds (`input.running_time()`)
- Flip your thermometer to JavaScript. Where did `elif` go?

### Helper notes
- Common bug: `if temp < 18` with no colon, or `else` at the wrong indent
- `=` sets, `==` compares. If someone writes `if steps = 50:` it's a great moment to explain why
- The real micro:bit's temperature sensor reads the chip temperature, so it reads a bit warm. Worth a "why might that be?" chat

---

## Week 4: Loops Save Typing

### Say this as people arrive
"Today we find out why programmers like typing: one line of a loop can do the work of loads of blocks."

### Goal: loops draw pictures
Circles that grow, one each time round the loop:

```python
OLED.init(128, 64)
for i in range(10):
    OLED.draw_circle(64, 32, i * 3)
    basic.pause(200)
```

Then flip to Blocks. Now a loop inside a loop: a grid of squares, 8 across and 4 down.

```python
OLED.clear()
for y in range(4):
    for x in range(8):
        OLED.draw_rectangle(x * 16, y * 16, x * 16 + 12, y * 16 + 12)
```

Imagine drawing 32 squares with 32 blocks!

### Change It
- Change `i * 3` to `i * 6`. What goes wrong, and why? (The screen is only 64 dots high.)
- Move the circles' middle: change `64, 32` to somewhere else
- Make the squares smaller and fit more in. How many can you fit?
- Put the circles inside `basic.forever`, with `OLED.clear()` at the start, so they keep growing again

### Then: lists
A list is lots of values in one variable. Notes are frequencies (262 is middle C):

```python
notes = [262, 294, 330, 349, 392, 440, 494, 523]

def on_button_pressed_a():
    for note in notes:
        music.play_tone(note, 300)
input.on_button_pressed(Button.A, on_button_pressed_a)
```

Change the list to write your own tune. Want it backwards? `notes.reverse()`.

A list can be drawn as a bar chart, too. Each bar is a rectangle standing on the bottom of the screen:

```python
heights = [10, 25, 40, 30, 55, 20]
OLED.clear()
for i in range(len(heights)):
    x = i * 20 + 4
    OLED.draw_rectangle(x, 63 - heights[i], x + 14, 63)
```

Change the numbers in the list and the chart changes. Can you make a bar chart of your tune's notes?

### Stretch
- Traffic lights on the breadboard from the intro course, in Python, with each stage's name on the screen. Put red, amber and green LEDs beside the screen, on pins P0, P1 and P2, wired like Step 2 of the intro course's [traffic lights](../../Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/traffic_lights.md#step-2-three-leds-on-the-breadboard):

  ![Wiring diagram: the micro:bit in the Kitronik breakout. Jumper wires from pins 0, 1 and 2 to the red, amber and green LEDs' long legs, and from 0V to the minus line. Each LED's short leg has a resistor up to the minus line.](../../Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/diagrams/traffic_2_breadboard.png)

```python
OLED.init(128, 64)

def on_forever():
    OLED.clear()
    OLED.write_string_new_line("STOP")
    pins.digital_write_pin(DigitalPin.P0, 1)   # red on
    basic.pause(3000)
    OLED.write_string_new_line("Get ready")
    pins.digital_write_pin(DigitalPin.P1, 1)   # amber on
    basic.pause(1000)
    OLED.clear()
    OLED.write_string_new_line("GO")
    pins.digital_write_pin(DigitalPin.P0, 0)
    pins.digital_write_pin(DigitalPin.P1, 0)
    pins.digital_write_pin(DigitalPin.P2, 1)   # green on
    basic.pause(3000)
    OLED.clear()
    OLED.write_string_new_line("Stopping")
    pins.digital_write_pin(DigitalPin.P2, 0)
    pins.digital_write_pin(DigitalPin.P1, 1)   # amber on
    basic.pause(1000)
    pins.digital_write_pin(DigitalPin.P1, 0)
basic.forever(on_forever)
```

  Can you make it shorter with a list of pins and a loop? Add a pedestrian button on A?
- Draw a smiley face with a circle, two small filled circles and a line
- `#` starts a comment: words for humans that the micro:bit ignores. Add comments to explain your code to your family.

### Helper notes
- `range(5)` gives 0, 1, 2, 3, 4. Off-by-one confusion is normal (and never goes away, ask any of us...)
- Screen coordinates: x is across (0 left to 127 right), y is down (0 top to 63 bottom). y going *down* surprises people who've done graphs at school
- The traffic light LEDs share the breadboard with the screen: the diagram's holes for the LEDs (columns 3 to 17) don't clash with the screen's (24 to 27)

---

## Week 5: Talking Micro:bits

### Say this as people arrive
"Find a partner and pick a radio group number between 1 and 255 that no one else is using. Today your micro:bits send each other messages, and they show up on your screen."

Have a sheet of paper (or the whiteboard) where pairs write their group number, so groups don't clash.

### Goal: a two-way messenger, Python first
Both people in the pair write this (with their own group number):

```python
OLED.init(128, 64)
radio.set_group(7)

def on_button_pressed_a():
    radio.send_string("hi")
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_received_string(receivedString):
    OLED.write_string_new_line(receivedString)
radio.on_received_string(on_received_string)
```

The simulator shows **two** micro:bits once you use radio, so you can check the radio part before downloading. Then download to both real micro:bits. Whole messages, no waiting for them to scroll. After about 8 messages they run off the bottom: the next part fixes that.

### Functions with inputs
`on_received_string(receivedString)` is a function that is *given* something: the message. That's what the bit in brackets is. Write your own, which keeps the chat on the screen by clearing it when it's full:

```python
lines = 0

def show_message(message):
    global lines
    if lines == 8:
        OLED.clear()
        lines = 0
    OLED.write_string_new_line(message)
    lines += 1
```

Then use `show_message(receivedString)` instead of `OLED.write_string_new_line(receivedString)`. Show your own messages too, so it reads like a real chat: `show_message("me: hi")` when you press A.

### Change It
- Button B sends a different message
- Add a beep to `show_message` (`music.play_tone(880, 100)`), so you hear when a message arrives
- Send a number instead with `radio.send_number` and `radio.on_received_number`. Turn it into a remote-control dice that shows "They rolled 4"

### Stretch
- Rock, paper, scissors: shake to pick a random 0, 1 or 2, send it, show both choices on the screen. Who won? (Each micro:bit needs to remember its own choice in a variable)
- Hot potato: a number gets sent back and forth, going down by 1 each time. Show the number on the screen. Whoever's holding it at 0 loses
- Techno:bit (from the intro course) is all radio. Have a look at its code in Python: https://github.com/mtg101/Techno-bit

### Helper notes
- Clashing group numbers cause chaos (and some hilarity). The whiteboard list avoids it
- Common bug: `set_group` inside a button function instead of at the top, so it only gets set after pressing A
- Strings sent by radio are limited to about 19 characters
- If the chat runs off the bottom before 8 lines, change `8` to a smaller number (still to check on a real screen: see the questions at the top)

---

## Week 6: Real Python

### Say this as people arrive
"No blocks today! We're using the same Python that grown-up programmers use on the micro:bit. Open python.microbit.org."

### Goal: your shake dice again, in MicroPython
Same dice as week 1, but in the official micro:bit Python editor, https://python.microbit.org/.

MicroPython needs a driver for the screen: Kitronik's free files, from https://github.com/KitronikLtd/micropython-microbit-kitronik-oled. Add `ssd1306.py` and `ssd1306_text.py` to the project (**Project** → **Add file**; a helper can put them on each laptop beforehand). Text goes on a grid of 12 columns and 5 rows:

```python
from microbit import *
import random
from ssd1306 import initialize, clear_oled
from ssd1306_text import add_text

initialize()
clear_oled()
add_text(0, 0, "Shake me!")

while True:
    if accelerometer.was_gesture('shake'):
        clear_oled()
        add_text(0, 2, "You rolled " + str(random.randint(1, 6)))
    sleep(100)
```

Send it to the micro:bit with **Send to micro:bit**. (The editor's simulator doesn't have the screen, so this one needs the real thing.)

### Same ideas, different names
Put week 1's MakeCode Python next to this. What's the same? What's different?
- `from microbit import *`, `import random` and the two `from ssd1306...` lines: MicroPython makes you ask for things before you use them. Even the screen's commands come from files you add
- No `on_gesture` events. Instead a `while True:` loop that keeps checking. Same job, different style
- `add_text` instead of `OLED.write_string_new_line`, `sleep` instead of `basic.pause`
- `str(...)` turns the number into text, so it can join onto `"You rolled "`

This is a really useful lesson: **every library names things its own way.** Programmers look things up all the time. The cheat sheet's MicroPython section and the editor's **Reference** tab are where to look.

### Change It
- Button A shows a heart on the micro:bit's own screen (`if button_a.was_pressed():` and `display.show(Image.HEART)`): two screens, one program
- Put your name on the bottom row with `add_text(0, 4, "...")`
- Rebuild your step counter from week 3, on the big screen (no `global` needed in a `while` loop!)

### Then: make anything
Last half hour: pick something from the course and rebuild it in MicroPython, or invent your own. Ideas: the radio messenger (`import radio`, `radio.on()`, `radio.config(group=7)`, `radio.send(...)`, `radio.receive()`), the thermometer (`temperature()`), a tune (`import music`, `music.play(music.NYAN)`).

### Showing off
Last 5 minutes: families arrive, students show what they made. The screens make it easy to see what each program does!

### Stretch, and what's next
- MicroPython on the micro:bit is very close to the Python you'd use on a laptop. Next steps at home: https://projects.raspberrypi.org/en/pathways (Python pathway) or https://microbit.org/projects/make-it-code-it/?filters=python
- Have a peek at how the same thing looks in a "real" laptop Python program. `print("Hello")` instead of `add_text(0, 0, "Hello")`

### Helper notes
- **Send to micro:bit** needs Chrome or Edge (WebUSB). Otherwise **Save** downloads a `.hex` to drag onto the MICROBIT drive
- First flash can take a while because it installs MicroPython onto the micro:bit
- `ImportError` means the driver files aren't in the project. Add them again (**Project** → **Add file**)
- `was_pressed()` vs `is_pressed()`: was = "has it been pressed since I last asked", is = "is it held down right now". Some students will hit this, it's a nice puzzle
- If it's the last session before a break, families will ask how to keep going: point them at the handout links. No account needed for either editor, and the micro:bit only version works at home with no kit
