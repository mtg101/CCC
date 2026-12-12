# micro:bit Blocks to Python
## Week 2: Typing Is Coding
Week 2 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb2-2](https://mtg101.github.io/CCC/mb2-2)** ([TV version](https://mtg101.github.io/CCC/mb2-2/tv))

How every class works, how to flip between Blocks and Python, and how to ask for help: [the course page](students.md). Stuck on a name? The [cheat sheet](cheatsheet.md) has blocks, Python and JavaScript side by side.

Last week you read Python. This week you write it, and you break it on purpose.

### Quick win: a name badge, written in Python
1. Start a **New Project**, and switch to **Python** before adding any blocks.
2. Type this yourself (no copy and paste!), with your own name:

```python
basic.show_string("Hello!")

def on_button_pressed_a():
    basic.show_icon(IconNames.HEART)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    basic.show_string("My name is Sam")
input.on_button_pressed(Button.B, on_button_pressed_b)
```

3. Flip to **Blocks** to check it's what you expected. Then download it and wear your badge.

Handy tricks:
- Type `basic.` and a list pops up. Arrow keys and **Enter** pick from it.
- Stuck? Drag a block from the toolbox into your Python, and it writes the code for you.

**What's `def`?** It means "define": here's a set of instructions with a name. The line after tells the micro:bit when to run them. The lines pushed in (indented) are what's inside. **In Python, the indent is the block.**

### Bug hunt (change it)
Break your code one way at a time. Read the red squiggle or error message, then fix it.
- Delete the `:` at the end of a `def` line
- Remove the spaces in front of `basic.show_icon(...)`
- Change `Button.A` to `button.a`
- Delete one of the `"` marks
- Misspell `show_string` as `show_strng`

What happens if you try to flip to Blocks while there's an error?

### Challenge
- Add buttons A and B pressed together (hint: `Button.AB`)
- Animate your badge: several `show_icon` lines with `basic.pause(500)` between them
- In pairs: put ONE bug in each other's code, swap laptops, and race to fix it

### Download it to your micro:bit
Try your code in the simulator first, then:
1. Plug your micro:bit into the laptop with the USB cable.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is on the real micro:bit!
4. Plug in the battery pack, unplug the cable, and take it for a walk.
5. Changed your code? Download it again.

---

[← Week 1](week_1.md) · [All weeks](students.md) · [Week 3 →](week_3.md)
