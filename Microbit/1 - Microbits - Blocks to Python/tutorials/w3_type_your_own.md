# Week 3 · micro:bits: Blocks to Python
## Type one yourself
Your first typed program: it says hello, shows a heart on button A, and your name on button B. In MakeCode: https://makecode.microbit.org/ · Stuck on a name? The [cheat sheet](../cheatsheet.md).

![What you'll make, in the simulator: it scrolls Hello!, then shows a heart when button A is pressed.](../images/week_3/hello.gif)

1. Start a **[New Project](https://makecode.microbit.org/)**.
2. Switch to **Python** before adding anything: use the switch at the top. If it says **JavaScript**, click the arrow ▾ next to it and pick **Python**.
3. Delete anything already there, and type this (no copy and paste!), with your own name instead of Sam.

```python
basic.show_string("Hello!")

def on_button_pressed_a():
    basic.show_icon(IconNames.HEART)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    basic.show_string("My name is Sam")
input.on_button_pressed(Button.B, on_button_pressed_b)
```

**Type it exactly as shown.** Computers are fussy: capital letters, dots, brackets, quotes and colons `:` all matter. So do the **indents**: the lines pushed in, under each `def`. When you press **Enter** after a line ending in `:`, the editor pushes the next line in for you. To come back out for the line after, press **Backspace**. (Pushing a line in by hand? Press **Tab**.)

![Typing in MakeCode's Python editor: after the def line and Enter, the next line starts pushed in. After that line, Enter then Backspace comes back out for the line after.](../images/week_3/indent.gif)

**Predict first:** what do you think it'll do before you press anything at all? (Look for the line that isn't inside a `def`.)

**Did it work?** The simulator scrolls **Hello!**. Click **A**: a heart. Click **B**: your name. A red squiggly line under something means a typing mistake: hover over it, and check that line against the code above.

### Tricks that save typing
- **The popup list.** After `basic.`, the editor suggests what can come next. You don't have to type it all: the arrow keys and **Enter** pick from the list. Real programmers use this all the time.

  ![Typing basic and a dot: a list pops up with show_number, show_leds, show_icon and more. Typing show_i narrows it to show_icon, and Enter picks it.](../images/week_3/autocomplete.gif)

- **The long lines are the button lines.** `def on_button_pressed_a():` and `input.on_button_pressed(Button.A, on_button_pressed_a)` are the hardest to type. Shortcut: flip to **Blocks**, drag in an **on button A pressed** block, and flip back. MakeCode writes both lines for you, and you type what goes inside.
- **Stuck on any line?** The same trick: flip to **Blocks**, add the block you need, and flip back. It writes the Python for you.

### Spot the same shape as the dice
Like the dice in [Read your first Python](w3_read_python.md): each `def` names a set of instructions, the lines pushed in are what's inside, and the line after says when to run them. The first line isn't in a `def` at all, so it runs once, as soon as the micro:bit starts (like **on start**). **In Python, the indent is the block.**

### Change it
- Show a different picture on A (type `IconNames.` and look at the list).
- Add something for shaking it (stuck? the flip trick above writes the lines for you).

---

Done? Go back to the tab with [Week 3's page](../week_3.md) for the next one: the [bug hunt](w3_bug_hunt.md).
