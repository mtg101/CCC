# micro:bits: Blocks to Python
## Week 3: Blocks Are Python Too
Week 3 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-3](https://mtg101.github.io/CCC/mb-btp-3)** ([TV version](https://mtg101.github.io/CCC/mb-btp-3/tv))

How every class works, and how to ask for help: [the course page](students.md). Stuck on a name? The [cheat sheet](cheatsheet.md) has blocks and Python side by side.

**Asking for help?** Say what you're trying to do and what happens instead, like "I typed the dice code, but there's a red line under `randint`", not just "it's broken".

Here's a secret: **every block you've used has a Python version, and MakeCode can show it to you.** Same program, different writing. Today is about Python: flip between blocks and Python, read it, make your own blocks (functions), type your first program, fix its bugs, and keep numbers in variables: steps 1 to 5. **Get as far as the bug hunt (step 4):** that's the important bit, and variables can carry on at home. Got through step 5? Pick something from **More**.

### Start here: Week 1's dice, flipped to Python
1. Open MakeCode, https://makecode.microbit.org/ (it opens in a new tab), and click **New Project**. It starts with two empty blocks, **on start** and **forever**: drag them onto the blocks list to delete them, or they'll show up in the Python too. Build the dice from Week 1 again: it's three blocks. **on shake** → **show number**, with **pick random 1 to 6** inside it. Test it: click **SHAKE** on the simulator.

   ![The dice in Blocks: on shake, show number, with pick random 1 to 6 inside it.](images/week_3/dice_blocks.png)

2. Now **flip** it to Python. At the top of MakeCode there's a switch with two halves: **Blocks**, and a second half that says **JavaScript** or **Python**.
   - **It says Python?** Click it.
   - **It says JavaScript?** Click the little **arrow ▾** on its right, and pick **Python**. From then on MakeCode remembers.
   - Code full of `{ }` and `;`? That's JavaScript, another language. Use the arrow to pick **Python** instead.

   ![The switch at the top of MakeCode: Blocks, then JavaScript, then a down arrow. The arrow's menu has JavaScript and Python in it.](images/week_3/switch_javascript.png)

   You should see:

   ![The dice in MakeCode's Python: def on_gesture_shake():, then basic.show_number(randint(1, 6)) pushed in, then input.on_gesture(Gesture.SHAKE, on_gesture_shake).](images/week_3/dice_python.png)

**What just happened?** You didn't change your program at all: you changed how MakeCode **shows** it, like a clock with hands and a digital clock: the same time, shown two ways. Click **SHAKE** again: it still works. Flip back and forth as much as you like.

### 1. Read your first Python
So far you've coded by snapping blocks together. Most programmers **type** their code instead, in a **programming language**. **Python** is one of the most popular: it runs websites, science experiments, games and AI.

Every bit of those three lines comes from one of your blocks (flip back and forth to compare):

| Python | Your block |
|---|---|
| `def on_gesture_shake():` | the inside of **on shake** (just below) |
| `basic.show_number(` ... `)` | **show number**, from the **Basic** drawer |
| `randint(1, 6)` | **pick random 1 to 6**, from **Math**: "rand" for random, "int" for integer (a whole number) |
| `input.on_gesture(Gesture.SHAKE, on_gesture_shake)` | the top of **on shake**, from **Input** |

- **The word before the dot is the drawer the block came from:** `basic.` is **Basic**, `input.` is **Input**.
- **Pushed in (indented) means inside.** `basic.show_number` is pushed in because it's inside **on shake**. In Python, the indent is the block.
- **The brackets `( )` hold what goes in the block's gap:** `randint(1, 6)` sits in **show number**'s brackets, as **pick random** sits in its gap.

**Why two lines?** Why does one block, **on shake**, turn into two lines of Python? Because **on shake** does two jobs at once: it **holds the instructions** (roll the dice), and it **says when** to run them (when it's shaken). Python splits the two jobs:
- **`def on_gesture_shake():`** holds the instructions (`def` is short for **define**, and the `:` means "the instructions start on the next line"). It makes a **function**: a set of instructions with a name. On its own, a function does nothing until something runs it.
- **`input.on_gesture(Gesture.SHAKE, on_gesture_shake)`** says when: "when it's shaken, run `on_gesture_shake`". No brackets after the name here: you're handing it over, to run later.

![on shake does two jobs. In Blocks, its top says when (on shake), and the blocks inside say what to do (show a random number). In Python, the what to do comes first, in green: def on_gesture_shake(): and basic.show_number(randint(1, 6)), a function called on_gesture_shake. Then the when, in orange: input.on_gesture(Gesture.SHAKE, on_gesture_shake), if it's shaken, run on_gesture_shake.](ideas/blocks_to_python.png)

**Change it, by typing** (in the Python):
- Change `6` to `20`, and click **SHAKE** a few times. **Predict first:** what will the blocks look like now? Say it, then flip back to **Blocks** and check.
- Change `SHAKE` to `LOGO_UP` (delete `SHAKE`, then type a dot after `Gesture` to see the choices). How do you roll the dice now? (In the simulator, tilt it with your mouse: move the pointer down to the gold pins along the bottom edge.)

**What's different about typing?** Blocks only snap in where they fit, so they stop some mistakes. When you type, nothing stops you, and the computer reads every letter exactly as you typed it: spelling, capital letters, brackets and spaces all matter. You'll find and fix those mistakes in the bug hunt, below.

### 2. Functions: make your own blocks
A **function** is like a block you make yourself (in Scratch, **My Blocks**): make one, then use it again and again. Try it:
1. Flip to **Blocks**. Under **Advanced**, open **Functions**, click **Make a Function...**, call it `roll`, and click **Done**.
2. Drag **show number** (with **pick random** still in it) out of **on shake** and into **function roll**.
3. From **Functions**, drag **call roll** into the empty **on shake**. Then add an **on button A pressed** (in **Input**) with another **call roll** inside. Test it: shake, then click **A**. Two ways to roll, and the rolling's written once.

![In Blocks: function roll holds show number, pick random 1 to 6. On shake calls roll, and so does on button A pressed.](images/week_3/roll_blocks.png)

4. **Predict first:** what will the Python look like? Then flip:

```python
def roll():
    basic.show_number(randint(1, 6))

def on_gesture_shake():
    roll()
input.on_gesture(Gesture.SHAKE, on_gesture_shake)

def on_button_pressed_a():
    roll()
input.on_button_pressed(Button.A, on_button_pressed_a)
```

`def roll():` is your own block. **`roll()`, with brackets, runs it** (that's **call roll**). So every **on** block is a function too: MakeCode makes it and names it for you, then the line after hands it over to run later.

**Change it:** make **roll** play a sound as well (in **Music**). It works on shake *and* on A, and you only changed one place: that's why programmers love functions.

### 3. Type one yourself
Your first typed program: it says hello, shows a heart on button A, and your name on button B.

![What you'll make, in the simulator: it scrolls Hello!, then shows a heart when button A is pressed.](images/week_3/hello.gif)

1. Start a **[New Project](https://makecode.microbit.org/)**, and switch to **Python**.
2. A new project already has **on start** and **forever** in it, so the Python has a few lines, like `basic.forever(on_forever)`. Click in the code, press **Ctrl+A** to select it all, and **Delete**. Then type this (no copy and paste!), with your own name instead of Sam.

```python
basic.show_string("Hello!")

def on_button_pressed_a():
    basic.show_icon(IconNames.HEART)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    basic.show_string("My name is Sam")
input.on_button_pressed(Button.B, on_button_pressed_b)
```

**Type it exactly as shown.** Capital letters, dots, brackets, quotes and colons `:` all matter. So do the **indents**.

**Indents: the pushed-in lines.** An **indent** is the space at the start of a line. In Python it means **inside**: the line under each `def` is pushed in, so it's inside that function, like a block inside **on button A pressed**. A line that isn't pushed in isn't inside anything.
- **The editor does most of it for you:** press **Enter** after a line ending in `:`, and the next line starts pushed in. To come back out for the line after, press **Backspace**.

  ![Typing in MakeCode's Python editor: after the def line and Enter, the next line starts pushed in. After that line, Enter then Backspace comes back out for the line after.](images/week_3/indent.gif)

- **By hand:** press **Tab**, the key on the left above **Caps Lock**, to push a line in. It puts in 4 spaces (pressing the space bar 4 times does the same). **Shift + Tab** brings it back out. Select lots of lines first, and Tab or Shift + Tab moves them all at once.

  ![The keys for indents, on a keyboard: Tab, above Caps Lock, pushes a line in (4 spaces). Shift and Tab together bring it back out. Backspace, at the start of a line, backs out. Enter, after a line ending in a colon, pushes the next line in for you.](ideas/indent_keys.png)

- **Line them up exactly:** every line inside the same `def` needs the same indent. If one's out by a space, Python gets confused.

**Did it work?** The simulator scrolls **Hello!**. Click **A**: a heart. Click **B**: your name. Then flip to **Blocks**: here's what you typed.

![The typed program as blocks: on start shows the string Hello!, on button A pressed shows a heart, on button B pressed shows the string My name is Sam.](images/week_3/hello_blocks.png)

Same shape as the dice: each `def` is the inside of a block, the pushed-in lines are what's inside it, and the line after says when to run it. The first line isn't in a `def`, so it's **on start**.

**More blocks, and their Python.** It's always the same pattern: the block's name with `_` for spaces, after its drawer's name.

| Block | Python |
|---|---|
| **show icon** (heart) | `basic.show_icon(IconNames.HEART)` |
| **pause** 500 ms | `basic.pause(500)` |
| **play melody** (in **Music**) | `music.play(...)` |
| **on start** | no `def`: just write it at the top, not pushed in |
| **on button A pressed** | `def on_button_pressed_a():` then, after the lines inside, `input.on_button_pressed(Button.A, on_button_pressed_a)` |
| **set** score **to** 0 | `score = 0` |

More in the [cheat sheet](cheatsheet.md). Can't remember one? Drag the block in, and flip.

**Tricks that save typing:**
- **The popup list.** After `basic.`, the editor suggests what can come next: the arrow keys and **Enter** pick from the list.

  ![Typing basic and a dot: a list pops up with show_number, show_leds, show_icon and more. Typing show_i narrows it to show_icon, and Enter picks it.](images/week_3/autocomplete.gif)

- **Stuck on a line?** Flip to **Blocks**, drag in the block you need, and flip back: MakeCode writes the Python for you. Great for the long button lines.

**Change it:** show a different picture on A (type `IconNames.` and look at the list). Add something for shaking it.

### 4. Bug hunt
A **bug** is a mistake in code. Everyone makes them, every day, even people who code for a job. Finding and fixing them is **debugging**. The editor spots some for you: a **red squiggly line** under the problem. Hover over it to read what's wrong: the message can be confusing, but it tells you **where** to look.

![A squiggle: the Hello program's def line for button A with its colon missing: a small red squiggle after the brackets, and hovering over it says: expecting ':'.](images/week_3/squiggle.png)

Break your Hello program on purpose, one way at a time. **Predict first:** will it get a squiggle, and where? Read it, then fix it before the next one (**Ctrl+Z** undoes).
- Delete the `:` at the end of a `def` line
- Remove the spaces in front of `basic.show_icon(...)`
- Put **one** space in front of `input.on_button_pressed(Button.A, ...)`
- Change `Button.A` to `button.a`
- Delete one of the `"` marks
- Misspell `show_string` as `show_strng`

What happens if you try to flip to Blocks while there's a bug? **From now on,** when you get a squiggle: read it, look at that line (and the one above), and check the fussy bits: spelling, capitals, brackets, quotes, colons and indents.

### 5. Variables
A **variable** is a box with a name that holds a number (or words). Each link opens in a new tab.
- The official **[Counter](https://microbit.org/projects/make-it-code-it/counter/)**: count with the buttons. Build it in Blocks from its page's **MakeCode** code (not its Python tab: that's Week 5's Python), flip it, find the variable.
- Then **[a hungry pet](tutorials/w3_hungry_pet.md)**: variables, by typing.

### More
- **[A pet to look after](tutorials/w3_pet_project.md):** grow your hungry pet into a big program, with food, fun, moods, sleep and sounds.
- **[Guess the Python](tutorials/w3_guess_the_python.md):** build some blocks, guess what the Python looks like, then flip and check.
- The official **[micro:bit pet](https://microbit.org/projects/make-it-code-it/microbit-pet/)**: another pet that needs looking after. How is it different from your hungry pet? Borrow an idea.
- **[Challenges: Python first](tutorials/w3_challenges.md):** seven to try, getting harder. Type them in Python, and only flip to Blocks at the end: a thermometer with opinions, a rocket launch, your own `def`, a stopwatch, higher or lower...
- The official **[Graphical dice](https://microbit.org/projects/make-it-code-it/graphical-dice/)**: Week 1's dice, with dots instead of numbers.
- The official **[Rock, paper, scissors](https://microbit.org/projects/make-it-code-it/rock-paper-scissors/)**: the classic game, for two players with two micro:bits.

### Download it to your micro:bit
Try it in the simulator first. Then plug your micro:bit in with the USB cable and click **Download**.
- **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps, click your micro:bit in the list, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
- **After that,** **Download** puts it straight on. Changed your code? Download it again.

### Before you go
- **Show your family** what you made at pickup: leave it running on your micro:bit.
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, take a photo of the **link**, or copy it onto paper. It opens in MakeCode at home, no account needed. Anyone with the link can see it, so don't put your full name, school or photo in it. More: [Keeping your projects](../saving.md).
- **Missed this class, or want to play at home?** [The finished code](tutorials/w3_finished_code.md): every program from this week, ready to copy and paste. **Not in class:** you learn by typing it and fixing it, so if you're stuck, ask an assistant.

### For families
- **What we did:** Your child found that every MakeCode block has a Python version, which MakeCode can show, and started reading and typing Python: functions, fixing bugs, and variables, with a hungry virtual pet.
- **At home:** Open their **Share** link at [makecode.microbit.org](https://makecode.microbit.org/), or copy a program from [the finished code](tutorials/w3_finished_code.md). No micro:bit needed: every project runs in the editor's **simulator**, the picture of a micro:bit on screen.
- **Buying:** Want one of your own? Not needed, but a **micro:bit V2 Go** kit (the micro:bit, a USB cable and a battery pack), about £18 plus postage, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack).

---

[← Week 2](week_2.md) · [All weeks](students.md) · [Week 4 →](week_4.md)
