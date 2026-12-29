# Week 3 · micro:bits: Blocks to Python
## Finished code: Blocks Are Python Too
> **Only for a class you missed, or to play with at home.** In class, don't copy and paste: you learn by typing the code and fixing it. Stuck? Ask an assistant.

Every program from Week 3's tutorials, finished, ready to copy and paste. (Not the challenges: they're yours to work out.)

**How to use it:**
1. Start a **New Project** in MakeCode: https://makecode.microbit.org/
2. Switch to **Python** at the top (the switch says Blocks and JavaScript or Python).
3. Click in the code, select it all (**Ctrl+A**) and paste over it (**Ctrl+V**).
4. Try it in the simulator, then [download it](../../connecting.md). Flip back to **Blocks** to see the blocks it makes.

### Start here: the dice
From: [Week 3's page](../week_3.md)

```python
def on_gesture_shake():
    basic.show_number(randint(1, 6))
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

### Type one yourself
From: [Week 3's page](../week_3.md)

```python
basic.show_string("Hello!")

def on_button_pressed_a():
    basic.show_icon(IconNames.HEART)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    basic.show_string("My name is Sam")
input.on_button_pressed(Button.B, on_button_pressed_b)
```

### A hungry pet (with button B)
From: [its tutorial](w3_hungry_pet.md)

```python
pet = "Biscuit"
food = 3
basic.show_string(pet)

def on_button_pressed_a():
    global food
    food = food + 1
    basic.show_number(food)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global food
    food = food - 1
    basic.show_number(food)
    if food == 0:
        basic.show_icon(IconNames.SAD)
input.on_button_pressed(Button.B, on_button_pressed_b)
```

### A pet to look after (all five steps)
From: [its tutorial](w3_pet_project.md)

```python
food = 3
fun = 3
asleep = False

def show_mood():
    if asleep:
        basic.show_icon(IconNames.ASLEEP)
    elif food == 0 or fun == 0:
        basic.show_icon(IconNames.SAD)
    elif food >= 4 and fun >= 4:
        basic.show_icon(IconNames.HAPPY)
    else:
        basic.show_icon(IconNames.MEH)

show_mood()

def on_button_pressed_a():
    global food
    if food < 5:
        food += 1
        music.play(music.builtin_playable_sound_effect(soundExpression.giggle), music.PlaybackMode.IN_BACKGROUND)
    show_mood()
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global fun
    if fun < 5:
        fun += 1
        music.play(music.builtin_playable_sound_effect(soundExpression.happy), music.PlaybackMode.IN_BACKGROUND)
    show_mood()
input.on_button_pressed(Button.B, on_button_pressed_b)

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

def on_logo_pressed():
    global asleep
    asleep = not asleep
    show_mood()
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)
```

### Your turn: shake it (one answer: yours can be different)
From: [its tutorial](w3_pet_project.md)

```python
food = 3
fun = 3
asleep = False

def show_mood():
    if asleep:
        basic.show_icon(IconNames.ASLEEP)
    elif food == 0 or fun == 0:
        basic.show_icon(IconNames.SAD)
    elif food >= 4 and fun >= 4:
        basic.show_icon(IconNames.HAPPY)
    else:
        basic.show_icon(IconNames.MEH)

show_mood()

def on_button_pressed_a():
    global food
    if food < 5:
        food += 1
        music.play(music.builtin_playable_sound_effect(soundExpression.giggle), music.PlaybackMode.IN_BACKGROUND)
    show_mood()
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global fun
    if fun < 5:
        fun += 1
        music.play(music.builtin_playable_sound_effect(soundExpression.happy), music.PlaybackMode.IN_BACKGROUND)
    show_mood()
input.on_button_pressed(Button.B, on_button_pressed_b)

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

def on_logo_pressed():
    global asleep
    asleep = not asleep
    show_mood()
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)

def on_gesture_shake():
    global fun
    basic.show_icon(IconNames.SURPRISED)
    if fun > 0:
        fun -= 1
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

---

Back to [Week 3's page](../week_3.md).
