# Week 4 · micro:bits: Blocks to Python
## Two races
Two quick jobs, in pairs: one of you in **Blocks**, the other in **Python**, each on your own laptop. **Swap** who does Blocks and who does Python from the [8-ball](w4_magic_8ball.md). It's Blocks against Python, not you against your partner: count how many changes each one takes. MakeCode: https://makecode.microbit.org/

![Race 1's program in the simulator: press A, and a heart, a small heart, a smiley, a surprised face, a diamond, a small diamond and a heart again show one after another, then the screen clears.](../images/week_4/races.gif)

### Race 1: make everything twice as fast
1. The **Python** partner: start a **[New Project](https://makecode.microbit.org/)**, switch to **Python** (the switch at the top: if it says **JavaScript**, click the arrow ▾ and pick **Python**), and **copy** this in (copying is fine for this one): pictures one after another, with lots of **pause**s.

   ```python
   def on_button_pressed_a():
       basic.show_icon(IconNames.HEART)
       basic.pause(500)
       basic.show_icon(IconNames.SMALL_HEART)
       basic.pause(500)
       basic.show_icon(IconNames.HAPPY)
       basic.pause(500)
       basic.show_icon(IconNames.SURPRISED)
       basic.pause(500)
       basic.show_icon(IconNames.DIAMOND)
       basic.pause(500)
       basic.show_icon(IconNames.SMALL_DIAMOND)
       basic.pause(500)
       basic.show_icon(IconNames.HEART)
       basic.pause(500)
       basic.clear_screen()
   input.on_button_pressed(Button.A, on_button_pressed_a)
   ```

2. The **Blocks** partner does the same on their laptop, then flips it to **Blocks**. Now you both have the same program, one as Blocks and one as Python. Click **A** on the simulator: the pictures play.
3. **Race:** make every pause twice as quick (500 becomes 250).
   - **Blocks:** find every **pause** block and change it.
   - **Python:** press **Ctrl+H** (find and replace). Find `500`, replace with `250`, and click **Replace all** (the last button on the replace line).

   ![MakeCode's find and replace box: find 500, replace with 250, and the Replace all button.](../images/week_4/find_replace.png)

**The score:** Blocks needed 7 changes, one block at a time (miss one and it's wrong). Python needed **one**, however long the program. Now look at the whole program in **Blocks**, then **Python**. Which one fits on the screen?

### Race 2: the 7 times table
Show 7, 14, 21... all the way to 84 (7 × 12), one after another, when you press A. **Swap** again.
- **Blocks:** you could use 12 **show number** blocks, or find a loop that does it.
- **Python:** type this in a **[New Project](https://makecode.microbit.org/)**:

```python
def on_button_pressed_a():
    for n in range(1, 13):
        basic.show_number(7 * n)
input.on_button_pressed(Button.A, on_button_pressed_a)
```

**Predict first:** it says `13`. Will the last number be 7 × 13 (91), or 7 × 12 (84)? Click **A** and watch to the end.

`for n in range(1, 13):` runs the pushed-in line once for each number, with `n` being 1, then 2, then 3... (more on loops in the next step). `range(1, 13)` is the numbers from 1 up to 12 (it stops just *before* 13). Now change it to the 9 times table. **The score:** in Python, one number. In 12 blocks, 12 numbers (and a loop in Blocks is fiddly to build). Now imagine the 7 times table up to 7 × 100.

---

Done? Go back to the tab with [Week 4's page](../week_4.md) for the next one: [loops and lists](w4_loops_and_lists.md).
