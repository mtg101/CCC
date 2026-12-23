# Week 3 · micro:bits: Blocks to Python
## A hungry pet: variables, by typing
A pet that gets hungry, typed in Python. In MakeCode: https://makecode.microbit.org/ · Stuck on a name? The [cheat sheet](../cheatsheet.md).

![The hungry pet in the simulator: button A pressed, and it shows how much food it has, 4.](../images/week_3/pet.png)

A **variable** is a box with a name that holds something (like the count in the official [Counter](https://microbit.org/projects/make-it-code-it/counter/)). In Python you make one just by typing its name, `=`, and what goes in it.

Start a **[New Project](https://makecode.microbit.org/)** and switch to **Python** (the switch at the top: if it says **JavaScript**, click the arrow ▾ and pick **Python**). Type this:

```python
pet = "Biscuit"
food = 3
basic.show_string(pet)

def on_button_pressed_a():
    global food
    food = food + 1
    basic.show_number(food)
input.on_button_pressed(Button.A, on_button_pressed_a)
```

**Predict first:** `food` starts at 3. What number will it show the first time you click **A**? And the third time?

**Did it work?** The simulator scrolls **Biscuit**. Click **A**: it shows 4, then 5, then 6...

- **`=` doesn't mean "equals"** here. It means "put this in the box". So `food = food + 1` means "take what's in `food`, add 1, and put it back".
- **Quotes or no quotes?** `"Biscuit"` has quotes: it's words (programmers say a **string**). `3` has none: it's a number, so you can do maths with it (a whole number: programmers say an **integer**).
- **`global food`** means "use the `food` box from the top, not a new one": the `food` inside this `def` is the same box as the one at the top. Delete it and see what happens.
- **Names** can't have spaces. Use `_` instead: `pet_name`, `high_score`.

### Change it
Flip to Blocks: where did your variables go? Then flip back and change the Python:
- Give your pet your own name for it.
- Button B: the pet eats, so `food` goes down by 1. When `food` gets to 0, show a sad face (hint: `if food == 0:`: two equals asks a question, more on that in the next project). (Stuck on a line? Flip to **Blocks**, add the block you need, and flip back: MakeCode writes the Python for you.)
- A shortcut: `food += 1` does the same as `food = food + 1`. Try it.
- Try `food = "3"` (with quotes) at the top. What goes wrong, and why?

---

Done? Go back to the tab with [Week 3's page](../week_3.md) for **More**: [a pet to look after](w3_pet_project.md) grows this pet.
