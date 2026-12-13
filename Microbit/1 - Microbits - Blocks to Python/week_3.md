# micro:bits: Blocks to Python
## Week 3: Blocks Are Python Too
Week 3 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-3](https://mtg101.github.io/CCC/mb-btp-3)** ([TV version](https://mtg101.github.io/CCC/mb-btp-3/tv))

How every class works, and how to ask for help: [the course page](students.md). Stuck on a name? The [cheat sheet](cheatsheet.md) has blocks and Python side by side.

**Listen to this first.** A helper will play you **[Techno:bit](https://github.com/mtg101/Techno-bit)**: one micro:bit playing a whole tune, bass, tune and drums all at once. You can't do that with blocks. It's written in **Python**, a language real programmers use every day. And here's the secret: your blocks have been writing Python for you the whole time.

### Quick win: a shake dice, then flip it
1. Start a **New Project**. Build a dice in blocks: **on shake** → **show number**, with **pick random 1 to 6** inside it.
2. Test it in the simulator: click **SHAKE** on the micro:bit on the left.
3. Click **Python** at the top of MakeCode. You should see:

```python
def on_gesture_shake():
    basic.show_number(randint(1, 6))
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

That's the same program, written as Python!

**Change it, by typing:** change `6` to `20`, then flip back to **Blocks**. What happened to the blocks? Change `SHAKE` to `LOGO_UP` (delete `SHAKE`, then type a dot after `Gesture` to see the choices). How do you roll the dice now?

### Then: type one yourself
Start a **New Project** and switch to **Python** before adding anything. Type this (no copy and paste!), with your own name:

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
- Type `basic.` and a list pops up. The arrow keys and **Enter** pick from it.
- Stuck? Flip to **Blocks**, add the block you need, and flip back: it writes the Python for you.

**What's `def`?** It means "define": a set of instructions with a name. The line after it says when to run them. The lines pushed in (indented) are what's inside. **In Python, the indent is the block.**

### Bug hunt
Break your code one way at a time. Read the red squiggle (hover over it), then fix it:
- Delete the `:` at the end of a `def` line
- Remove the spaces in front of `basic.show_icon(...)`
- Change `Button.A` to `button.a`
- Delete one of the `"` marks
- Misspell `show_string` as `show_strng`

What happens if you try to flip to Blocks while there's a bug?

### Then: flip your own projects
Open something you made in Weeks 1 or 2 (a game, your invented machine, your fruit piano) and click **Python**. Read it: which line does what? Then change it **by typing**: a different number, a different sound, a different picture. Flip back to check.

### Challenge
- A thermometer with opinions: **if** it's below 18, show "COLD", **elif** below 24, a happy face, **else** "HOT". Type it in Python, using `input.temperature()`. Flip to Blocks: what did `elif` turn into?
- Add buttons A and B pressed together (hint: `Button.AB`).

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
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, or copy the **link** onto paper. It opens in MakeCode at home, no account needed. More: [Keeping your projects](../saving.md).
- **Want your own micro:bit?** Get a **micro:bit V2 Go** kit: the micro:bit with a USB cable and a battery pack, about **£18 plus postage**, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack). Everything we do in class also works in the simulator at home, for free.

---

[← Week 2](week_2.md) · [All weeks](students.md) · [Week 4 →](week_4.md)
