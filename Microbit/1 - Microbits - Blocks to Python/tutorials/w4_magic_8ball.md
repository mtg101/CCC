# Week 4 · micro:bits: Blocks to Python
## A magic 8-ball, two ways
Ask it a question, shake it, and it answers. In pairs: one of you makes it in **Blocks**, the other in **Python**, each on your own laptop, in a **New Project** in MakeCode: https://makecode.microbit.org/. Both give it **6** answers. It's not a race between you: take your time. The difference shows up when you **change** it, at the end.

![The magic 8-ball in Blocks: on shake, pick a random answer from a list and show it.](../images/week_4/8ball_blocks.png)

### The list's numbers
A **list** holds lots of things, in order, under one name. In Python it's in square brackets `[ ]`, with commas between the things. In Blocks, a list is called an **array**: it's the same thing. Each thing has a number saying where it is, and the numbers start at 0:

| | `"Yes"` | `"No"` | `"Maybe"` |
|---|---|---|---|
| Its number | 0 | 1 | 2 |

So a list of 3 things is numbered 0 to 2, and a list of 6 is numbered 0 to 5. `len(answers)` is how many things are in the list.

### Blocks
1. In **Arrays**, drag **set text list to array of "a" "b" "c"** into **on start**. Rename `text list` to `answers` (click the name, **Rename variable**).
2. Type your answers into the boxes. Click the **+** to add another box, until there are 6.
3. **On shake** (in **Input**) → **show string**. Into it, drag the **get value at 0** block (in **Arrays**), and make sure its first box says **answers**.
4. Put **pick random 0 to 10** (in **Math**) where the 0 is, and change the 10 to 5. Why 5, not 6? (Look at the list's numbers above.)
5. Test it: click **SHAKE** on the simulator. An answer scrolls past.

### Python
Switch to **Python** (the switch at the top: if it says **JavaScript**, click the arrow ▾ and pick **Python**). Type this, with your own answers if you like. You can carry on onto a new line after any comma:

```python
answers = ["Yes", "No", "Maybe", "Ask again", "Definitely",
           "No way"]

def on_gesture_shake():
    basic.show_string(answers[randint(0, len(answers) - 1)])
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

**Reading the long line:** `randint(0, len(answers) - 1)` picks a random number from 0 to (how many answers, take away 1): with 6 answers, that's 0 to 5, one for each answer. Then `answers[...]` gets the answer with that number. The Python version works it out itself: `len(answers)` counts the list for you.

### Compare: now change it
Shake both, in the simulator (click **SHAKE**) or on a real micro:bit. Now both of you **add 4 more answers**, to make 10:
- **Blocks:** click **+** four times, type each answer, then find **pick random 0 to 5** and change it to 9. Forget that last bit, and your new answers never come up.
- **Python:** type the 4 answers into the list. That's it: `len(answers)` counts them for you.

**Predict first:** Blocks partner, before you change the 5 to 9: which answers do you think will never come up? Shake it a few times and see, then change it.

Now imagine 100 answers, or 5 lists like this. That's why programmers type: changing typed code is quick, and the computer does the counting.

---

Done? Go back to the tab with [Week 4's page](../week_4.md) for what's next. More Blocks against Python: [two races](w4_two_races.md).
