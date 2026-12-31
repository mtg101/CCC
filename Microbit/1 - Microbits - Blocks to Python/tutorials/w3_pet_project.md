# Week 3 · micro:bits: Blocks to Python
## A pet to look after: your first big program
Your [hungry pet](w3_hungry_pet.md) only ever gets fuller. A real pet gets hungry and bored, sulks when you forget it, and needs its sleep. Build one, a step at a time, in Python, in MakeCode: https://makecode.microbit.org/ · Stuck on a name? The [cheat sheet](../cheatsheet.md).

![The pet in the simulator: it starts in a "meh" mood; A feeds it, B plays with it, and when it's had both it's happy.](../images/week_3/pet_project.gif)

By the end it's about 40 lines: the biggest program you've written. Test each step in the simulator before the next. Start a **[New Project](https://makecode.microbit.org/)**, and switch to **Python**.

### Step 1: two needs and a mood
Your pet needs **food** and **fun**, each from 0 to 5. A function, `show_mood`, looks at both and shows a face:

```python
food = 3
fun = 3

def show_mood():
    if food == 0 or fun == 0:
        basic.show_icon(IconNames.SAD)
    elif food >= 4 and fun >= 4:
        basic.show_icon(IconNames.HAPPY)
    else:
        basic.show_icon(IconNames.MEH)

show_mood()
```

- **A function** is a set of instructions with a name you choose, after `def`. Unlike `on_button_pressed_a`, nothing joins `show_mood` to a button: it only runs when you **call** it, by writing its name with brackets, `show_mood()`, like the last line. Write it once, and call it from anywhere: soon every button calls it.
- **`:` and indents work for `if` and `else` just as for `def`:** a line ending in `:` says "what's inside comes next", and the lines pushed in under it are inside it. This `if` is inside a `def`, so what's inside the `if` is pushed in twice. (Each push is 4 spaces: press Enter after a `:` and the editor does it for you.)
- **`==` (two equals) asks a question:** "are these the same?" One `=` puts something in a box; two `==` compares. So `food == 0` asks "is `food` 0?"
- **`>=`** means "more than, or the same as": `food >= 4` asks "is `food` 4 or more?" (`<` is "less than" and `>` is "more than", like in maths.)
- **`or`** means either one will do: no food **or** no fun makes it sad.
- **`and`** means both: it's only happy with lots of food **and** lots of fun.
- **`elif`** means "else if": checked only if the ones above it weren't true. **`else`** catches everything left.

**Predict first:** `food` and `fun` are both 3. Which face do you think it'll show: sad, happy or "meh"?

**Did it work?** It shows a "meh" face. Change `food = 3` to `food = 0`: sad. Make both 5: happy. Put them back to 3.

### Step 2: look after it
**A** feeds it and **B** plays with it, up to 5. Add this at the end:

```python
def on_button_pressed_a():
    global food
    if food < 5:
        food += 1
    show_mood()
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global fun
    if fun < 5:
        fun += 1
    show_mood()
input.on_button_pressed(Button.B, on_button_pressed_b)
```

**Did it work?** Click **A**, then **B**: happy! `food < 5` asks "is `food` less than 5?", and `food += 1` is the hungry pet's shortcut for `food = food + 1`. `global` is back from the hungry pet too: the `food` inside the `def` is the same box as the one at the top.

### Step 3: time passes
Real pets get hungry and bored on their own. Every 5 seconds, both go down by 1 (but not below 0). Add this at the end:

```python
def on_forever():
    global food, fun
    basic.pause(5000)
    if food > 0:
        food -= 1
    if fun > 0:
        fun -= 1
    show_mood()
basic.forever(on_forever)
```

`food -= 1` takes 1 away: the opposite of `+=`. **Predict first:** click **A** and **B** until it's happy, then leave it alone. How many seconds until it looks sad? **Did it work?** Leave it alone and watch: it goes from happy to "meh" to sad. Now it needs you!

### Step 4: bedtime
Touch the **logo** (the gold oval on the front) to put it to sleep, and again to wake it. Asleep, it doesn't get hungry or bored. Make these changes:

At the top, under `fun = 3`:

```python
asleep = False
```

`False` and `True` (with capital letters) are Python's "no" and "yes" (programmers call them **booleans**: a box that's only ever yes or no). Then **replace** your `show_mood` with this one, which checks for sleep first:

```python
def show_mood():
    if asleep:
        basic.show_icon(IconNames.ASLEEP)
    elif food == 0 or fun == 0:
        basic.show_icon(IconNames.SAD)
    elif food >= 4 and fun >= 4:
        basic.show_icon(IconNames.HAPPY)
    else:
        basic.show_icon(IconNames.MEH)
```

`if asleep:` is short for "if `asleep` is `True`": no `==` needed, because `asleep` is already a yes or a no.

Add the logo. `not` turns `True` into `False`, and `False` into `True`:

```python
def on_logo_pressed():
    global asleep
    asleep = not asleep
    show_mood()
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)
```

And **replace** your `on_forever`, so it only gets hungry and bored when it's awake (look how the indents go in one more step):

```python
def on_forever():
    global food, fun
    basic.pause(5000)
    if not asleep:
        if food > 0:
            food -= 1
        if fun > 0:
            fun -= 1
    show_mood()
basic.forever(on_forever)
```

**Did it work?** Click the logo in the simulator: a sleeping face, and its needs stay put. Click it again to wake it.

### Step 5: sounds
The micro:bit V2 has a speaker. Add a giggle when it's fed, and a happy sound when you play. The first line goes under `food += 1`, the second under `fun += 1`, indented the same:

```python
        music.play(music.builtin_playable_sound_effect(soundExpression.giggle), music.PlaybackMode.IN_BACKGROUND)
        music.play(music.builtin_playable_sound_effect(soundExpression.happy), music.PlaybackMode.IN_BACKGROUND)
```

That's a long line to type: flip to **Blocks**, find **play giggle until done** in **Music** (near the bottom, under **micro:bit (V2)**), drop it inside the **if** in **on button A pressed** (under **change food by 1**), change **until done** to **in background**, and flip back to see where MakeCode puts it. **Then [download your code to the micro:bit](../../connecting.md)** and look after your pet on a real micro:bit, on battery.

### Your turn: shake it
No code to copy this time: write it yourself. When you **shake** your pet, it gets dizzy: it shows a surprised face, and loses 1 fun (but never goes below 0).

**Hint:** you've seen every piece already. The shake is the dice's, from [Week 3's Start here](../week_3.md#start-here-week-1s-dice-flipped-to-python), and losing fun without going below 0 is in Step 3. Don't forget `global`. Test it with **SHAKE** on the simulator.

**Stuck?** Ask your partner or the person next to you first, then an assistant.

### Change it
- **A sleeping pet can't eat:** pressing A while it's asleep does nothing. (Hint: `if food < 5 and not asleep:`.)
- **Too easy? Too hard?** Change the `5000`, or make fun go down faster than food.
- **Your own pet:** its own faces (**show leds**, flipped from Blocks), its own sounds, and a name it scrolls when it wakes up.

---

Done? Go back to the tab with [Week 3's page](../week_3.md), and try something from **More**.
