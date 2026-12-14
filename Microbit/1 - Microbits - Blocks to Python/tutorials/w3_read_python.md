# Week 3 · micro:bits: Blocks to Python
## Read your first Python
Use your dice from Start here, flipped to Python. Stuck on a name? The [cheat sheet](../cheatsheet.md) has blocks and Python side by side.

So far you've coded by snapping blocks together. Most programmers don't use blocks: they **type** their code, as words and symbols, in a **programming language**. There are hundreds of languages. **Python** is one of the most popular in the world: it runs websites, science experiments, games and AI. MakeCode shows your program as blocks to make it easy to start, but it can show you exactly the same program as Python.

![Flipping the switch: the dice's blocks turn into three lines of Python, then back into the same blocks.](../images/week_3/flip.gif)

### Line by line
Three lines, and every bit of them comes from one of your blocks. Read them with your blocks in mind (flip back to look if you like):

```python
def on_gesture_shake():
    basic.show_number(randint(1, 6))
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

| The Python | What it means | Your block |
|---|---|---|
| `def on_gesture_shake():` | "Here's a set of instructions, called `on_gesture_shake`." `def` is short for **define**. The `:` at the end means "the instructions start on the next line". | The inside of **on shake** |
| `basic.show_number(randint(1, 6))` | The instructions. This line is **pushed in** (indented), and that's how Python knows it's inside. `show_number` is the block's name, with `_` instead of spaces. The brackets `( )` hold what goes in the block's gap: `randint(1, 6)` is **pick random 1 to 6** ("rand" for random, "int" for integer, a whole number). | **show number**, with **pick random** inside |
| `input.on_gesture(Gesture.SHAKE, on_gesture_shake)` | "When the micro:bit is **shaken**, run `on_gesture_shake`." This line joins the shake to the instructions. | The top of **on shake** |

### Two things to spot
- **The word before the dot is the drawer the block came from.** `basic.show_number` is in the **Basic** drawer, and `input.on_gesture` is in **Input**. Look at the drawers' names in Blocks: `music.`, `led.` and `radio.` are drawers too. That's how Python keeps hundreds of commands tidy.
- **The order looks back to front.** In Blocks, **on shake** sits on top. In Python, the instructions come first, then the line that says when to run them.

### What's different about typing?
The ideas are the ones you already know: things that happen when you press a button, loops, `if`, variables. Only the way you write them changes. But blocks only snap in where they fit, so they stop you making some mistakes. When you type, nothing stops you typing something wrong, and the computer reads every letter exactly as you typed it: spelling, capital letters, brackets and spaces all matter. You'll learn to find and fix those mistakes in the [bug hunt](w3_bug_hunt.md).

### Change it, by typing
- Change `6` to `20`, then flip back to **Blocks**. What happened to the blocks?
- Change `SHAKE` to `LOGO_UP` (delete `SHAKE`, then type a dot after `Gesture` to see the choices). How do you roll the dice now?

---

Done? Go back to the tab with [Week 3's page](../week_3.md) for the next one: [type one yourself](w3_type_your_own.md).
