# Week 3 · micro:bits: Blocks to Python
## A hungry pet: variables, by typing
MakeCode: https://makecode.microbit.org/ · Stuck on a name? The [cheat sheet](../cheatsheet.md).

![The hungry pet in the simulator: button A pressed, and it shows how much food it has, 4.](../images/week_3/pet.png)

A variable is a box with a name that holds something (you met one in [Guess the Python](w3_guess_the_python.md)'s counter). In Python you make one just by typing its name, `=`, and what goes in it. Start a **New Project** in Python and type this: a pet that gets hungry.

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

- **`=` doesn't mean "equals"** here. It means "put this in the box". So `food = food + 1` means "take what's in `food`, add 1, and put it back".
- **Quotes or no quotes?** `"Biscuit"` has quotes: it's words (programmers say a **string**). `3` has none: it's a number, so you can do maths with it.
- **`global food`**, like the counter's `global score`: the `food` inside this `def` is the same box as the one at the top. Delete it and see what happens.
- **Names** can't have spaces. Use `_` instead: `pet_name`, `high_score`.

### Change it
Flip to Blocks: where did your variables go? Then flip back and change the Python:
- Give your pet your own name for it.
- Button B: the pet eats, so `food` goes down by 1. When `food` gets to 0, show a sad face.
- A shortcut: `food += 1` does the same as `food = food + 1`. Try it.
- Try `food = "3"` (with quotes) at the top. What goes wrong, and why?

---

Done? Go back to the tab with [Week 3's page](../week_3.md), and try the [challenges](w3_challenges.md).
