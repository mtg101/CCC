# micro:bits: Blocks to Python
## Week 3: Blocks Are Python Too
Week 3 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-3](https://mtg101.github.io/CCC/mb-btp-3)** ([TV version](https://mtg101.github.io/CCC/mb-btp-3/tv))

How every class works, and how to ask for help: [the course page](students.md). Stuck on a name? The [cheat sheet](cheatsheet.md) has blocks and Python side by side.

**Asking for help?** Say what you're trying to do and what happens instead, like "I typed the dice code, but there's a red line under `randint`", not just "it's broken".

So far you've coded by snapping blocks together. Most programmers don't use blocks: they **type** their code, as words and symbols, in a **programming language**. There are hundreds of languages. **Python** is one of the most popular in the world: it runs websites, science experiments, games and AI.

Here's the secret: **your blocks have been Python all along.** MakeCode shows your program as blocks to make it easy to start, but it can show you exactly the same program as typed text. Today you flip between the two, learn to read Python, and type your first program.

**What's different about typing?** The ideas are the ones you already know: things that happen when you press a button, loops, `if`, variables. Only the way you write them changes. But blocks only snap in where they fit, so they stop you making some mistakes. When you type, nothing stops you typing something wrong, and the computer reads every letter exactly as you typed it: spelling, capital letters, brackets and spaces all matter. You'll see how to find and fix those mistakes later on.

### Quick win: Week 1's dice, flipped to Python
1. Start a **New Project**. Build the dice from Week 1 again: it's three blocks. **on shake** → **show number**, with **pick random 1 to 6** inside it.

   ![The dice in blocks: on shake, show number, pick random 1 to 6.](images/week_3/dice_blocks.png)

2. Test it in the simulator: click **SHAKE** on the micro:bit on the left.
3. Now **flip** it to Python. At the top of MakeCode there's a switch with two halves: **Blocks**, and a second half that says **JavaScript** or **Python**.
   - **It says Python?** Click it.
   - **It says JavaScript?** Click the little **arrow ▾** on its right, and pick **Python**. From then on MakeCode remembers, and the switch says Python.
   - Code full of `{ }` and `;`? That's JavaScript, another language. Use the arrow to pick **Python** instead.

   ![The switch at the top of MakeCode: Blocks, then JavaScript, then a down arrow. The arrow's menu has JavaScript and Python in it.](images/week_3/switch_javascript.png)

   You should see:

```python
def on_gesture_shake():
    basic.show_number(randint(1, 6))
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

**What just happened?** You didn't change your program at all: you changed how MakeCode **shows** it. The blocks and the Python are one program, shown two ways, like a clock with hands and a digital clock: the same time, shown differently. MakeCode can show it either way, so you can flip back and forth whenever you like. Click **SHAKE** again: it still works.

![Flipping the switch: the dice's blocks turn into three lines of Python, then back into the same blocks.](images/week_3/flip.gif)

### Reading your first Python
Three lines, and every bit of them comes from one of your blocks. Read them with your blocks in mind (flip back to look if you like):

| The Python | What it means | Your block |
|---|---|---|
| `def on_gesture_shake():` | "Here's a set of instructions, called `on_gesture_shake`." `def` is short for **define**. The `:` at the end means "the instructions start on the next line". | The inside of **on shake** |
| `basic.show_number(randint(1, 6))` | The instructions. This line is **pushed in** (indented), and that's how Python knows it's inside. `show_number` is the block's name, with `_` instead of spaces. The brackets `( )` hold what goes in the block's gap: `randint(1, 6)` is **pick random 1 to 6** ("rand" for random, "int" for integer, a whole number). | **show number**, with **pick random** inside |
| `input.on_gesture(Gesture.SHAKE, on_gesture_shake)` | "When the micro:bit is **shaken**, run `on_gesture_shake`." This line joins the shake to the instructions. | The top of **on shake** |

Two things to spot:
- **The word before the dot is the drawer the block came from.** `basic.show_number` is in the **Basic** drawer, and `input.on_gesture` is in **Input**. Look at the drawers' names in Blocks: `music.`, `led.` and `radio.` are drawers too. That's how Python keeps hundreds of commands tidy.
- **The order looks back to front.** In Blocks, **on shake** sits on top. In Python, the instructions come first, then the line that says when to run them.

**Change it, by typing:** change `6` to `20`, then flip back to **Blocks**. What happened to the blocks? Change `SHAKE` to `LOGO_UP` (delete `SHAKE`, then type a dot after `Gesture` to see the choices). How do you roll the dice now?

### Then: type one yourself
Start a **New Project** and switch to **Python** before adding anything (the same switch as before: if it says JavaScript, use the arrow ▾). Type this (no copy and paste!), with your own name.

**Type it exactly as shown.** Computers are fussy: capital letters, dots, brackets, quotes and colons `:` all matter. So do the **indents**: the lines pushed in, under each `def`. When you press **Enter** after a line ending in `:`, the editor pushes the next line in for you. To come back out for the line after, press **Backspace**. (Pushing a line in by hand? Press **Tab**.)

![Typing in MakeCode's Python editor: after the def line and Enter, the next line starts pushed in. After that line, Enter then Backspace comes back out for the line after.](images/week_3/indent.gif)

```python
basic.show_string("Hello!")

def on_button_pressed_a():
    basic.show_icon(IconNames.HEART)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    basic.show_string("My name is Sam")
input.on_button_pressed(Button.B, on_button_pressed_b)
```

Handy tricks:
- Did you notice the list that popped up while you typed? After `basic.`, the editor suggests what can come next. You don't have to type it all: the arrow keys and **Enter** pick from the list. Real programmers use this all the time. Try it on your next line.

  ![Typing basic and a dot: a list pops up with show_number, show_leds, show_icon and more. Typing show_i narrows it to show_icon, and Enter picks it.](images/week_3/autocomplete.gif)

- Stuck? Flip to **Blocks**, add the block you need, and flip back: it writes the Python for you.

**Spot the same shape as the dice:** each `def` names a set of instructions, the lines pushed in are what's inside, and the line after says when to run them. The first line isn't in a `def` at all, so it runs once, as soon as the micro:bit starts (like **on start**). **In Python, the indent is the block.**

### Bug hunt
A **bug** is a mistake in code. Everyone makes them, every day, even people who code for a job. Finding and fixing them is called **debugging**, and it's a big part of programming.

The editor spots some bugs for you: it puts a **red squiggly line** under the problem, like a spelling mistake. Hover your mouse over it to read what's wrong. The message can be confusing, but it tells you **where** to look, and that's the useful part. (Some bugs get no squiggle at all: the code runs, but does the wrong thing. You find those by testing.)

![The dice's def line with its colon missing: a small red squiggle after the brackets, and hovering over it says: expecting ':'.](images/week_3/squiggle.png)

So let's make some bugs on purpose, and learn what they look like. Break your code one way at a time. Read the red squiggle, then fix it before the next one:
- Delete the `:` at the end of a `def` line
- Remove the spaces in front of `basic.show_icon(...)`
- Change `Button.A` to `button.a`
- Delete one of the `"` marks
- Misspell `show_string` as `show_strng`

What happens if you try to flip to Blocks while there's a bug?

From now on, when you get a squiggle: read it, look at that line (and the one above it), and check the fussy bits: spelling, capitals, brackets, quotes, colons and indents.

### Then: variables, by typing
A variable is a box with a name that holds something (you met them in Week 1). In Python you make one just by typing its name, `=`, and what goes in it. Start a **New Project** in Python and type this: a pet that gets hungry.

```python
pet = "Biscuit"
food = 3
basic.show_string(pet)

def on_button_pressed_a():
    global food
    food = food + 1
    basic.show_number(food)
input.on_button_pressed(Button.A, on_button_pressed_a)
```

- **`=` doesn't mean "equals"** here. It means "put this in the box". So `food = food + 1` means "take what's in `food`, add 1, and put it back".
- **Quotes or no quotes?** `"Biscuit"` has quotes: it's words (programmers say a **string**). `3` has none: it's a number, so you can do maths with it.
- **`global food`** means "the `food` inside this `def` is the same box as the one at the top". Delete it and see what happens.
- **Names** can't have spaces. Use `_` instead: `pet_name`, `high_score`.

Flip to Blocks: where did your variables go? Then flip back and change the Python:
- Give your pet your own name for it.
- Button B: the pet eats, so `food` goes down by 1. When `food` gets to 0, show a sad face.
- A shortcut: `food += 1` does the same as `food = food + 1`. Try it.
- Try `food = "3"` (with quotes) at the top. What goes wrong, and why?

### Then: guess the Python
Each of these is a few blocks. For each one: build it in **Blocks** (a **New Project** each time), and **guess** what the Python will look like. Tell your neighbour, or write it down. Then flip to **Python** and check. Were you close? Then change the Python itself, by typing in it, to make it do something new. Flip back to Blocks: the blocks have changed too!

1. **A heartbeat:** **forever** → **show icon** (big heart), **pause** 500, **show icon** (small heart), **pause** 500. *Now change the Python:* make it beat faster.

   ![The blocks to build: forever: show icon big heart, pause 500, show icon small heart, pause 500.](images/week_3/guess_1_heartbeat.png)

2. **A counter:** **on start** → **set** `score` **to** 0. **On button A pressed** → **change** `score` **by** 1, **show number** `score`. *Look for:* `score = 0`, `score += 1` and `global score`, just like your pet. *Now change the Python:* make B take one away.

   ![The blocks to build: on start: set score to 0. On button A pressed: change score by 1, show number score.](images/week_3/guess_2_counter.png)

3. **Day or night:** **on button A pressed** → **if** **light level** < 50, **show icon** (a moon: draw it with **show leds**), **else** a sun. *Look for:* where the `if` and `else` go, and what's indented. *Now change the Python:* change 50 to a different number, and test it by covering the micro:bit.

   ![The blocks to build: on button A pressed: if light level is less than 50, show leds with a moon, else show leds with a sun.](images/week_3/guess_3_day_or_night.png)

4. **Do it again:** **on button A pressed** → **repeat** 4 **times**: **play tone Middle C** for 1/4 beat, **rest** 1/4 beat. *Look for:* `for index in range(4):`. *Now change the Python:* make it repeat 10 times.

   ![The blocks to build: on button A pressed: repeat 4 times: play tone Middle C for 1/4 beat until done, rest for 1/4 beat.](images/week_3/guess_4_repeat.png)

5. **Radio, from Week 2:** **on start** → **radio set group** (any number). **On button A pressed** → **radio send number** 1. **On radio received** receivedNumber → **show number** receivedNumber. *Look for:* `receivedNumber` *inside the brackets* of the `def` line. That's how the number that arrived gets handed in. *Now change the Python:* send a 2 from button B.

   ![The blocks to build: on start: radio set group 1. On button A pressed: radio send number 1. On radio received receivedNumber: show number receivedNumber.](images/week_3/guess_5_radio.png)

6. **Your own:** anything you made in Weeks 1 or 2. If it's under **My Projects** on this laptop, or you kept its **Share link** (type the link into the browser, then click **Edit**), open it and flip it. Or build a favourite again: it's quick the second time.

### Challenges: Python first
Got the hang of it? These start in **Python**: type them in a **New Project**, and only flip to **Blocks** at the end, to see what you made. Stuck on one line? Use the trick: flip, add that one block, flip back. They get harder as you go down.

1. **A thermometer with opinions:** **if** it's below 18, show "COLD", **elif** below 24, a happy face, **else** "HOT". Use `input.temperature()`. Flip to Blocks: what did `elif` turn into?
2. **Both buttons:** add something for A and B pressed together (hint: `Button.AB`).
3. **Rocket launch:** on button A, count down from 10 to 1, then show a rocket you drew and play a sound. Use a `for` loop: `for i in range(10):` counts 0 to 9, so what do you show to count *down*? (Hint: `10 - i`.)
4. **Your own `def`:** write `def celebrate():` with a picture and a tune inside. Then use `celebrate()` in **three** places: on button A, on shake, and on logo pressed. Change the tune once, and all three change. What does it look like in Blocks?
5. **A stopwatch:** button A remembers the time (`start = input.running_time()`), and button B shows how many seconds have passed since. `running_time` is in milliseconds: there are 1000 in a second. (Remember `global start`.) Count to 10 in your head, then check: how close were you?
6. **Higher or lower:** the micro:bit picks a secret number from 1 to 10 (`randint(1, 10)`). Button A adds 1 to your guess and shows it. Button B checks: a tick if you're right, "UP" if the secret's higher, "DOWN" if it's lower. Then a new secret, and keep score?
7. **Week 2's radio, in Python:** with a partner, type your own radio project from Week 2 (Morse code, a remote control, a guard alarm) in Python, without any blocks.

### Download it to your micro:bit
Try your code in the simulator first, then:
1. Plug your micro:bit into the laptop with the USB cable.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is on the real micro:bit!
4. Plug in the battery pack, unplug the cable, and take it for a walk.
5. Changed your code? Download it again.

### Before you go
- **Show your family** what you made at pickup: leave it running on your micro:bit.
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, or copy the **link** onto paper. It opens in MakeCode at home, no account needed. More: [Keeping your projects](../saving.md).
- **Want your own micro:bit?** Get a **micro:bit V2 Go** kit: the micro:bit with a USB cable and a battery pack, about **£18 plus postage**, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack). Everything we do in class also works in the simulator at home, for free.

---

[← Week 2](week_2.md) · [All weeks](students.md) · [Week 4 →](week_4.md)
