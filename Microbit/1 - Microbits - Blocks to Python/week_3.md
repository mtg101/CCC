# micro:bits: Blocks to Python
## Week 3: Blocks Are Python Too
Week 3 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-3](https://mtg101.github.io/CCC/mb-btp-3)** ([TV version](https://mtg101.github.io/CCC/mb-btp-3/tv))

How every class works: [the course page](README.md#for-students-how-every-class-works). Stuck on a name? The [cheat sheet](cheatsheet.md) has blocks and Python side by side.

**Asking for help?** Say what you're trying to do and what happens instead, like "I typed the dice code, but there's a red line under `randint`", not just "it's broken".

### Here's a secret
**Every block you've used has a Python version, and MakeCode can show it to you.** Same program, different writing.
- **What's Python?** A **programming language**: a way of writing code by typing words, not snapping blocks. There are lots of them, and Python is one of the most popular.
- **Why type?** Most coders type their code. Once you know it, it's quicker than dragging blocks, and it's what runs websites, games, science experiments and AI.
- **Why Python?** It's one of the easiest to read, so it's often the first one coders learn.
- **Not ready to type?** That's fine: Blocks is always allowed. [Some ways in](#struggling-with-python).
- **Today:** flip between blocks and Python, read it, type your first program, fix its bugs, keep numbers in variables, and make your own blocks. **Get through steps 1 to 4** (to variables): that's the important bit. Step 5 if you can, then **More**.

### Start here: Week 1's dice, flipped to Python
![Flipping the dice: in MakeCode, the switch says Blocks and JavaScript. The arrow next to it opens a menu with JavaScript and Python; picking Python turns the dice's blocks into three lines of Python, and clicking Blocks turns them back into the same blocks. Then the 6 in pick random is changed to 20 in Blocks, and flipping to Python again shows randint(1, 20).](images/week_3/flip.gif)

1. Open MakeCode, https://makecode.microbit.org/ (it opens in a new tab), and click **New Project**. It starts with two empty blocks, **on start** and **forever**: drag them onto the blocks list to delete them, or they'll show up in the Python too. Build the dice from Week 1 again: it's three blocks. **on shake** → **show number**, with **pick random 1 to 6** inside it. Test it: click **SHAKE** on the simulator.
2. Now **flip** it to Python. At the top of MakeCode there's a switch with two halves: **Blocks**, and a second half that says **JavaScript** or **Python**.
   - **It says Python?** Click it.
   - **It says JavaScript?** Click the little **arrow ▾** on its right, and pick **Python**. From then on MakeCode remembers.
   - Code full of `{ }` and `;`? That's JavaScript, another language. Use the arrow to pick **Python** instead.

   You should see three lines of Python, as in the animation at the top.

**What just happened?** You didn't change your program at all: you changed how MakeCode **shows** it, like a clock with hands and a digital clock: the same time, shown two ways. Click **SHAKE** again: it still works. Flip back and forth as much as you like.

### 1. Read your first Python
Here's how your dice's blocks became Python:

![One block, two jobs. On the left, the blocks: on shake, with show number pick random 1 to 6 inside it. On the right, the Python: def on_gesture_shake(): and basic.show_number(randint(1, 6)) in green, then input.on_gesture(Gesture.SHAKE, on_gesture_shake) in orange. Between them, two labels with arrows both ways: when points to shake in the block and to the orange line, and what to do points to show number and to the green lines. The two arrows into the Python cross. Underneath: what to do, show a random number; Python puts this first, and def gives these steps a name, on_gesture_shake. When: when it's shaken, do the on_gesture_shake steps; Python puts this last.](ideas/blocks_to_python.png)

**on shake** does two jobs: **when** (when it's shaken) and **what to do** (show a random number). Python writes them as two parts, the other way round: first the **what** (green, starting with `def`), then the **when** (orange). Three more things to spot:
- **The lower-case word before the dot is the drawer the block came from:** `basic.` is **Basic**, `input.` is **Input**. **Names with capitals are choices from a block's menu:** `Gesture.SHAKE` is **shake**, picked from **on shake**'s list. (`randint` is **pick random**: "rand" for random, "int" for integer, a whole number.)
- **Pushed in means inside.** `basic.show_number` is pushed in because it's inside **on shake**. In Python, the indent is the block.
- **Brackets `( )` hold what goes in the block's gap:** `randint(1, 6)` sits in **show number**'s brackets, as **pick random** sits in its gap.

**Change it, by typing** (in the Python): change `Gesture.SHAKE` to `Gesture.LOGO_UP`. **Predict first:** what will the blocks look like now? Say it, then flip back to **Blocks** and check. Try it on your micro:bit: [download it](#download-it-to-your-microbit), and hold it up with the logo at the top.

**This is MakeCode's own Python.** `basic.`, `input.` and `IconNames` are MakeCode's names for its blocks. In Week 5 you'll use the Python coders use on the micro:bit, where some names change, but the ideas you learn today (indents, brackets, `def`) stay the same.

### 2. Type one yourself
Your first typed program: it says hello, shows a picture on button A, and a message on B.

1. Start a **[New Project](https://makecode.microbit.org/)**, and switch to **Python**. It already has **on start** and **forever** in it, so the Python has a few lines, like `basic.forever(on_forever)`. Click in the code, press **Ctrl+A** to select it all, and **Delete**.
2. Type this (no copy and paste!), **in three goes**, clicking ▶ on the simulator to test after each: the first line (it scrolls Hello!), then the four lines for **A**, then the four for **B**. Make it yours: your own picture on A (type `IconNames.` and pick from the list), and your own words on B (a joke?). Python is fussy about the pushed-in lines: press **Enter** after a line ending in `:` and the next line is pushed in for you. A key you can't find, or a red squiggly line? See **Typing trouble?**, below the code.

```python
basic.show_string("Hello!")

def on_button_pressed_a():
    basic.show_icon(IconNames.HEART)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    basic.show_string("My name is Sam")
input.on_button_pressed(Button.B, on_button_pressed_b)
```

**Did it work?** The simulator scrolls **Hello!**. Click **A**: your picture. Click **B**: your words. Then flip to **Blocks**: here's what you typed.

![The typed program as blocks: on start shows the string Hello!, on button A pressed shows a heart, on button B pressed shows the string My name is Sam.](images/week_3/hello_blocks.png)

Same shape as the dice: each `def` is the inside of a block, the pushed-in lines are what's inside it, and the line after says when to do it. The first line isn't in a `def`, so it's **on start**.

**Stuck on a line?** Flip to **Blocks**, drag in the block you need, and flip back: MakeCode writes the Python for you. Type **A** yourself, though: that's how you learn the shape. The trick is fine for **B**.

**Typing trouble?** The keys you need, and Python's rules:
- **Indents: the pushed-in lines.** An **indent** is the space at the start of a line, and in Python it means **inside**, like the blocks inside **on shake**. Python is fussy about them:
  - **Enter** after a line ending in `:` pushes the next line in for you. **Backspace** brings the line after back out.
  - **Tab**, the key on the left above **Caps Lock**, pushes a line in (4 spaces), and **Shift + Tab** brings it back out. Select lots of lines first, and they all move.
  - **Line them up exactly:** every line inside the same `def` needs the same indent. If one's out by a space, Python gets confused.

  ![Typing in MakeCode's Python editor, with each key shown as it's pressed: after the def line, Enter starts the next line pushed in. After that line, Enter then Backspace comes back out. Then Tab pushes the last line in, inside the def, and Shift and Tab brings it back out.](images/week_3/indent.gif)

- `_` is **Shift** and **minus**, `"` is **Shift** and **2**, `:` is **Shift** and **;**, and `( )` are **Shift** and **9** and **0**.
- A list pops up as you type, with suggestions. **Enter** picks from it, so if it's in the way at the end of a line, press **Esc** first, then **Enter**.

  ![Typing basic and a dot: a list pops up with show_number, show_leds, show_icon and more. Typing show_i narrows it to show_icon, and Enter picks it.](images/week_3/autocomplete.gif)

- **A red squiggly line** under something means a mistake: hover over it to read what's wrong, and check that line against the code. (Step 3, the bug hunt, is all about these, with a better way to read them.)

![The keys for typing Python, on a UK keyboard: Tab, above Caps Lock, pushes a line in, and Shift and Tab together bring it back out. Shift with minus is an underscore, Shift with 2 is a double quote, Shift with semicolon is a colon, and Shift with 9 and 0 are brackets. Backspace, at the start of a line, backs out. Enter, after a line ending in a colon, pushes the next line in for you.](ideas/python_keys.png)

**More blocks, and their Python.** It's always the same pattern: the block's name with `_` for spaces, after its drawer's name.

| Block | Python |
|---|---|
| **show number** 5 | `basic.show_number(5)` |
| **pause** 500 ms | `basic.pause(500)` |
| **clear screen** | `basic.clear_screen()` |
| **on start** | no `def`: just write it at the top, not pushed in |
| **on shake** | `def on_gesture_shake():` then, after the lines inside, `input.on_gesture(Gesture.SHAKE, on_gesture_shake)` |
| **play melody** (in **Music**) | a long one: drag it in, and flip to see it |

More in the [cheat sheet](cheatsheet.md).

**Change it:** add something for shaking it (the table has the lines).

### 3. Bug hunt
A **bug** is a mistake in code. Everyone makes them, every day, even people who code for a job. Finding and fixing them is **debugging**. The editor spots some for you: a **red squiggly line** under the problem. Hold the mouse over it and its message pops up. The popup can cover your code, so click **View Problem** in it: the message moves into a strip under the line, covering nothing (the **×** on the strip's right closes it). It can be confusing, but it tells you **where** to look.

![Line 3's colon deleted: a red squiggle appears. The mouse moves over it and a message pops up, expecting ':' near backslash n (the end of the line). The mouse clicks View Problem in the popup, and the message moves into a strip under line 3. The colon typed back, and the squiggle goes.](images/week_3/squiggle_one.gif)

Break your Hello program on purpose, one way at a time. **Predict first:** will it get a squiggle, and where? Then read it, and fix it before the next one (**Ctrl+Z** undoes).
1. Delete the `:` at the end of a `def` line
2. Remove the spaces in front of `basic.show_icon(...)`
3. Put **one** space in front of `input.on_button_pressed(Button.A, ...)`
4. Change `Button.A` to `button.a`
5. Delete one of the `"` marks
6. Misspell `show_string` as `show_strng`
7. Change `Button.A` to `Button.B`, in A's last line. Squiggle? Now click **A**, and **B**.

<details>
<summary>What you should see, all seven (look after you've tried them; click to expand)</summary>

![The Hello program broken one way at a time, then each fixed with Ctrl+Z. Each time the mouse moves over the squiggle, its message pops up, and clicking View Problem moves it into a strip under its line: no colon on line 3, expecting ':' near backslash n; no spaces in front of line 4, expected an indented block; one space in front of line 5, inconsistent indentation; button.a, name 'button' is not defined; a missing quote on line 1, new line in a string, with squiggles all over the program; show_strng, module 'basic' has no attribute 'show_strng'. Last, Button.A changed to Button.B on line 5: no squiggle at all.](images/week_3/squiggle.gif)

1. **No `:`**: a squiggle at the end of line 3, "expecting ':' near `\n`" (`\n` means "the end of the line").
2. **No spaces**: "expected an indented block" on line 4. A `def` needs at least one pushed-in line.
3. **One space too many**: "inconsistent indentation" (MakeCode spells it "inconsitent"). Lines must line up exactly.
4. **`button.a`**: "name 'button' is not defined". Capitals matter: it's `Button`, with a capital B.
5. **A missing `"`**: lots of squiggles! The first one, "new line in a string" on line 1, is the real bug: one missing `"` confuses everything after it. Fix the **first** squiggle first.
6. **`show_strng`**: "module 'basic' has no attribute 'show_strng'": there's no block called that.
7. **`Button.B` in A's line**: **no squiggle**, but **A** does nothing, and **B** shows your words, not your picture. Python can't know you meant A. Flip to Blocks, and part of it turns grey.
</details>

What happens if you try to flip to Blocks while there's a bug? MakeCode says it can't, and offers to **discard** your Python (throw it away): always click **Stay in Python**, and fix the bug first. **From now on,** when you get a squiggle: read it, look at that line (and the one above), and check the fussy bits: spelling, capitals, brackets, quotes, colons and indents. And **no squiggle doesn't mean it's right**: test it too.

### 4. Variables
A **variable** is a box with a name that holds a number (or words). Each link opens in a new tab.
- The official **[Counter](https://microbit.org/projects/make-it-code-it/counter/)**: count with the buttons. Build it in Blocks from the **MakeCode** code on its page, flip it, and find the variable.
- Then **[a hungry pet](tutorials/w3_hungry_pet.md)**: variables, by typing.

### 5. Functions: make your own blocks
The green part of your dice, `def on_gesture_shake():`, is a **function**: a set of instructions with a name. A function is like a block you make yourself (in Scratch, **My Blocks**).

**Is the name special?** Open your dice again (or build it again: three blocks) and flip to **Python**. Change `on_gesture_shake` to `dice` in **both** places it appears. Does it still roll? Now change it back in **one** place only. What happens? The name's just a label: the **when** line hands the function over by its name, to run later, so the two must match.

**Make your own:**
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

`def roll():` is your own block. **`roll()`, with brackets, runs it** (that's **call roll**). Without brackets, as in the **when** lines, the name is handed over to run later.

**Change it:** make **roll** play a sound as well (in **Music**). It works on shake *and* on A, and you only changed one place: that's why coders love functions.

### Struggling with Python?
Typing code is new, and it's fine if it's slow. **Blocks is always allowed.** Every program on this page can be made in Blocks, so here's the whole hour with almost no typing. Go in order:
1. **Start here, the dice:** it's all Blocks. Build it, and flip it to Python.
2. **Step 1:** read the Python. For **Change it**, don't type: flip to **Blocks**, click **shake** on the **on shake** block, and pick **logo up**. Then flip to **Python**: what changed?
3. **Step 2, Hello:** build it in **Blocks** (the picture under the code shows the blocks). Flip to **Python**, and find each block's line. Your lines may be in a different order from the page: that's fine. Then change one word in the Python, like the name, and flip back.
4. **Step 3, the bug hunt:** bugs 1, 2 and 5 are only deleting. Predict, delete, read the squiggle, then **Ctrl+Z** puts it back.
5. **Step 4, variables:** the Counter is built in Blocks. The hungry pet can be built in Blocks too:
   - Make two variables, **pet** and **food** (**Variables** → **Make a Variable...**).
   - In **on start**: **set pet to** "Biscuit" (a text block, from **Text**, under **Advanced**), **set food to** 3, then **show string** with **pet** in it.
   - In **on button A pressed**: **change food by 1**, then **show number** with **food** in it.
   - Flip to **Python**, and find your two variables. Then do the pet's **Change it** in Blocks.
6. **Step 5, functions:** **Make your own** is made in Blocks: the `roll` function, and its **Change it**.

**Want to type a little?** Drag in the **on button** block in Blocks, flip, and type only the line that goes inside it.

Stuck, or finished? Ask an assistant. The Python can wait.

### More
**Finished fast?** The hard ones are at the bottom: **A pet to look after** (about 40 lines of Python) and the **Challenges**.

- **[Guess the Python](tutorials/w3_guess_the_python.md):** build some blocks, guess what the Python looks like, then flip and check.
- The official **[micro:bit pet](https://microbit.org/projects/make-it-code-it/microbit-pet/)**: another pet that needs looking after. How is it different from your hungry pet? Borrow an idea.
- The official **[Graphical dice](https://microbit.org/projects/make-it-code-it/graphical-dice/)**: Week 1's dice, with dots instead of numbers.
- The official **[Rock, paper, scissors](https://microbit.org/projects/make-it-code-it/rock-paper-scissors/)**: the classic game, for two players with two micro:bits.
- **[A pet to look after](tutorials/w3_pet_project.md):** grow your hungry pet into a big program, with food, fun, moods, sleep and sounds.
- **[Challenges: Python first](tutorials/w3_challenges.md):** seven to try, getting harder. Type them in Python, and only flip to Blocks at the end: a thermometer with opinions, a rocket launch, your own `def`, a stopwatch, higher or lower...
- **[A knob that mixes colours](tutorials/w3_colour_knob.md):** a real circuit, on a breadboard. Ask an assistant or the teacher if the club's kit has a **knob** and a **colour-changing LED** today. If it does, you can try building it: turn the knob, and the light changes colour.
- **Your own idea?** Want to try something an assistant showed the class, or have an idea of your own about this week? Ask an assistant: tell them what you'd like to make.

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
- **Want to buy the kit to try at home?**
  - **A micro:bit:** the **micro:bit V2 Go** kit (the micro:bit, a USB cable and a battery pack), about £18 plus postage, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack).

---

[← Week 2](week_2.md) · [All weeks](README.md#the-six-weeks) · [Week 4 →](week_4.md)
