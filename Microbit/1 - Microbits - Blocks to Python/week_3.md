# micro:bits: Blocks to Python
## Week 3: Blocks Are Python Too
Week 3 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-3](https://mtg101.github.io/CCC/mb-btp-3)** ([TV version](https://mtg101.github.io/CCC/mb-btp-3/tv))

How every class works, and how to ask for help: [the course page](students.md). Stuck on a name? The [cheat sheet](cheatsheet.md) has blocks and Python side by side.

**Asking for help?** Say what you're trying to do and what happens instead, like "I typed the dice code, but there's a red line under `randint`", not just "it's broken".

Here's a secret: **every block you've used has a Python version, and MakeCode can show it to you.** Same program, different writing. Today you flip between the two, learn to read Python, and type your first program.

**Coming up, at the end:** this week's big project, a pet to look after: your first big program. First, a warm up, to get you there.

### Start here: Week 1's dice, flipped to Python
1. Open MakeCode, https://makecode.microbit.org/ (it opens in a new tab), and click **New Project**. It starts with two empty blocks, **on start** and **forever**: drag them onto the blocks list to delete them, or they'll show up in the Python too. Build the dice from Week 1 again: it's three blocks. **on shake** → **show number**, with **pick random 1 to 6** inside it. Test it: click **SHAKE** on the simulator.

   ![The dice in Blocks: on shake, show number, with pick random 1 to 6 inside it.](images/week_3/dice_blocks.png)

2. Now **flip** it to Python. At the top of MakeCode there's a switch with two halves: **Blocks**, and a second half that says **JavaScript** or **Python**.
   - **It says Python?** Click it.
   - **It says JavaScript?** Click the little **arrow ▾** on its right, and pick **Python**. From then on MakeCode remembers.
   - Code full of `{ }` and `;`? That's JavaScript, another language. Use the arrow to pick **Python** instead.

   ![The switch at the top of MakeCode: Blocks, then JavaScript, then a down arrow. The arrow's menu has JavaScript and Python in it.](images/week_3/switch_javascript.png)

   You should see:

```python
def on_gesture_shake():
    basic.show_number(randint(1, 6))
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

**What just happened?** You didn't change your program at all: you changed how MakeCode **shows** it, like a clock with hands and a digital clock: the same time, shown two ways. Click **SHAKE** again: it still works. Flip back and forth as much as you like.

### Today
Each one opens in a new tab. Go in order: each one uses the one before.

**Warm up:**
1. **[Read your first Python](tutorials/w3_read_python.md):** what each of those three lines means, and which block it came from.
2. **[Type one yourself](tutorials/w3_type_your_own.md):** your first typed program, with a few tricks that save typing.
3. **[Bug hunt](tutorials/w3_bug_hunt.md):** break your code on purpose, and learn what the red squiggles mean.
4. **Variables:** the official **[Counter](https://microbit.org/projects/make-it-code-it/counter/)**: count with the buttons. Build it in Blocks from its page's **MakeCode** code (not its Python tab: that's Week 5's Python), flip it, find the variable.
   - Then **[a hungry pet](tutorials/w3_hungry_pet.md)**: variables, by typing.

**This week's big project: a pet to look after**

![The pet in the simulator: it starts in a "meh" mood; A feeds it, B plays with it, and once it's had both it's happy.](images/week_3/pet_project.gif)

5. **[A pet to look after](tutorials/w3_pet_project.md):** grow your hungry pet into your first big program, with food, fun, moods, sleep and sounds.

### More
- **[Guess the Python](tutorials/w3_guess_the_python.md):** build some blocks, guess what the Python looks like, then flip and check.
- The official **[micro:bit pet](https://microbit.org/projects/make-it-code-it/microbit-pet/)**: another pet that needs looking after. How is it different from yours? Borrow an idea.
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
- **Missed this class, or want to play at home?** [The finished code](tutorials/w3_finished_code.md): every program from this week's tutorials, ready to copy and paste. **Not in class:** you learn by typing it and fixing it, so if you're stuck, ask an assistant.

### For families
- **What we did:** Your child found that every MakeCode block has a Python version, which MakeCode can show, and started reading and typing Python, building up to a virtual pet that needs feeding.
- **At home:** Open their **Share** link at [makecode.microbit.org](https://makecode.microbit.org/), or copy a program from [the finished code](tutorials/w3_finished_code.md). No micro:bit needed: every project runs in the editor's **simulator**, the picture of a micro:bit on screen.
- **Buying:** Want one of your own? Not needed, but a **micro:bit V2 Go** kit (the micro:bit, a USB cable and a battery pack), about £18 plus postage, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack).

---

[← Week 2](week_2.md) · [All weeks](students.md) · [Week 4 →](week_4.md)
