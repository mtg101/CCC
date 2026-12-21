# Week 4 · micro:bits: Blocks to Python
## Copy me: a memory game
The micro:bit shows a row of arrows: left, right, right... You copy them with **A** (left) and **B** (right). Get them all right and it adds one more. How long a row can you remember? Take your time: it's a memory game, not a speed one.

It's built on a **list**, and a **loop** that goes through it: this week's two big ideas, working together. Build it in pairs: one types, one checks, and swap at each step. In MakeCode, in Python: https://makecode.microbit.org/ · Stuck on a name? The [cheat sheet](../cheatsheet.md).

![Copy me in the simulator: it shows a left arrow and a right arrow, then A and B are pressed to copy them, and it shows a tick.](../images/week_4/copy_me.gif)

### Step 1: show a list of moves
Each move is a number: `0` for left, `1` for right. A loop shows them one at a time. Start a **[New Project](https://makecode.microbit.org/)**, switch to **Python**, and type:

```python
sequence = [0, 1, 1, 0]

def show_sequence():
    for move in sequence:
        if move == 0:
            basic.show_arrow(ArrowNames.WEST)
        else:
            basic.show_arrow(ArrowNames.EAST)
        basic.pause(300)
        basic.clear_screen()
        basic.pause(200)

show_sequence()
```

**Predict first:** look at `[0, 1, 1, 0]`. Which arrows do you think it'll show, in what order?

**Did it work?** Left, right, right, left. Why the `clear_screen()`? Try taking it out, and watch two rights in a row.

### Step 2: your turn
Now you copy it. `position` remembers how far you've got: 0 is the first move. Your press is checked against `sequence[position]`, the move at that place in the list. Add this at the end:

```python
position = 0

def check(button):
    global position
    if button == sequence[position]:
        position += 1
        basic.show_icon(IconNames.YES)
    else:
        basic.show_icon(IconNames.NO)
    basic.pause(300)
    basic.clear_screen()

def on_button_pressed_a():
    check(0)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    check(1)
input.on_button_pressed(Button.B, on_button_pressed_b)
```

`check` is a function that's handed something: the `button` in its brackets is `0` when A calls it, and `1` when B does (programmers call `button` a **parameter**: a box that's filled in each time the function's called). One function does the checking for both buttons.

**Did it work?** Press **A, B, B, A**: four ticks. Press the wrong one: a cross.

### Step 3: it grows
A list you know isn't much of a game. Start with one random move instead. **Change** the first line to:

```python
sequence = [randint(0, 1)]
```

Then add a function that adds one more random move to the end of the list (`append`), starts you at the beginning again, and shows the lot:

```python
def new_round():
    global position
    sequence.append(randint(0, 1))
    position = 0
    show_sequence()
```

`sequence` isn't in the `global` line: `append` adds to the list that's already in the box, so it doesn't need it. `global` is only needed to put something **new** in a box, like `position = 0`.

And **replace** your `check`, so that when you've copied the whole list, a new round starts. `len(sequence)` is how many moves are in the list:

```python
def check(button):
    global position
    if button == sequence[position]:
        position += 1
        if position == len(sequence):
            basic.show_icon(IconNames.YES)
            basic.pause(500)
            basic.clear_screen()
            new_round()
    else:
        basic.show_icon(IconNames.NO)
        basic.pause(300)
        basic.clear_screen()
```

**Did it work?** One arrow. Copy it: a tick, then two arrows. Copy those: three... (Now the tick only comes once you've copied the whole row: a right press in the middle shows nothing.)

### Step 4: game over
When you get one wrong, show your score (how many moves you remembered), then start again with a fresh list. **Replace** `check` one last time:

```python
def check(button):
    global position, sequence
    if button == sequence[position]:
        position += 1
        if position == len(sequence):
            basic.show_icon(IconNames.YES)
            basic.pause(500)
            basic.clear_screen()
            new_round()
    else:
        basic.show_icon(IconNames.NO)
        basic.pause(500)
        basic.show_number(len(sequence) - 1)
        sequence = [randint(0, 1)]
        position = 0
        basic.pause(1000)
        show_sequence()
```

**Predict first:** you copy a row of 3 arrows, then get one wrong in the next row of 4. What score do you think it'll show?

Why `len(sequence) - 1`? The list you got wrong is one longer than the last one you copied all the way through. And `sequence` is now in the `global` line, because `check` puts a whole new list in it.

**Did it work?** Play until you get one wrong: a cross, your score, and a new game. **[Download your code to the micro:bit](../../connecting.md)**, and challenge your partner. How far can you get?

### Now flip it to Blocks
Flip to **Blocks** and look at it. Every line you typed is a block, and the list and the loop are all there. Which would you rather build, and which would you rather change? That's this week's question.

### Change it
- **Four directions:** `randint(0, 3)`, with `ArrowNames.NORTH` and `ArrowNames.SOUTH` too. Two buttons aren't enough for four directions: copy them by tilting, or use shake and the logo for up and down. Your `show_sequence` needs an arrow for 2 and 3 too.
- **Faster as you go:** the longer the list, the shorter the pause in `show_sequence`.
- **A best score:** keep the highest score in its own variable, and show it at the start of each new game.
- **Sounds:** a different note for left and right, so you can play it by ear.

---

Done? Go back to the tab with [Week 4's page](../week_4.md), and try **More**.
