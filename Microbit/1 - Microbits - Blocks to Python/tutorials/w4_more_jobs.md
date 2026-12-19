# Week 4 · micro:bits: Blocks to Python
## More jobs, two ways
Jobs for a pair, each on your own laptop, in a **New Project** in MakeCode: https://makecode.microbit.org/. For each job, one of you does it in **Blocks** and the other in **Python** (the switch at the top: if it says **JavaScript**, click the arrow ▾ and pick **Python**). **Swap each time.** Time yourselves if you like. Then talk: which was quicker, and which was easier?

![A stick person waving on the simulator's lights, frame after frame.](../images/week_4/stick_person.gif)

### A waving stick person
Make an animation of a stick person waving, with **6 frames** (pictures), one after the other, in a **forever**.
- **Blocks:** 6 **show leds** blocks inside **forever**, clicking the dots of each one.
- **Python:** type the first frame, then **copy** it (select it, **Ctrl+C**), **paste** it 5 times (**Ctrl+V**), and change a few `#`s (on) and `.`s (off) in each, so the arms go down, out and up. (The three quotes, `"""`, start and end words that go over several lines: here each line is one row of lights.) (Tip: flip to **Blocks**, drag in a **forever**, and flip back: MakeCode types its first and last lines for you.) One way:

```python
def on_forever():
    basic.show_leds("""
        . . # . .
        . # # # .
        # . # . #
        . # . # .
        # . . . #
        """)
    basic.show_leds("""
        . . # . .
        # # # # #
        . . # . .
        . # . # .
        # . . . #
        """)
    basic.show_leds("""
        # . # . .
        . # # # #
        . . # . .
        . # . # .
        # . . . #
        """)
    basic.show_leds("""
        # . # . #
        . # # # .
        . . # . .
        . # . # .
        # . . . #
        """)
    basic.show_leds("""
        . . # . #
        # # # # .
        . . # . .
        . # . # .
        # . . . #
        """)
    basic.show_leds("""
        . . # . #
        . # # # .
        # . # . .
        . # . # .
        # . . . #
        """)
basic.forever(on_forever)
```

### A combo score
In lots of games, getting things right **in a row** scores more each time: your **streak**. Button A means "I got one right": the streak goes up by 1, and you score **10 times your streak** (10, then 20, then 30...). Button B means "I missed": the streak goes back to 0.
- **Blocks:**
  1. Make two variables (in **Variables**): `score` and `streak`. In **on start**, **set** both **to** 0.
  2. **On button A pressed** → **change** `streak` **by** 1. Then **set** `score` **to** ( `score` **+** ( 10 **×** `streak` ) ): that's a **+** block from **Math** with a **×** block inside it. Build it from the inside out. Then **show number** `score`.
  3. **On button B pressed** → **set** `streak` **to** 0, and **show icon** (a cross).
- **Python:**

```python
score = 0
streak = 0

def on_button_pressed_a():
    global score
    global streak
    streak = streak + 1
    score = score + 10 * streak
    basic.show_number(score)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global streak
    streak = 0
    basic.show_icon(IconNames.NO)
input.on_button_pressed(Button.B, on_button_pressed_b)
```

Python does the `×` first, then the `+`, like in maths at school.

### Rename a variable
Use the combo score from just above. Rename `streak` to `combo` **everywhere** it's used.
- **Blocks:** click the variable's name, then **Rename variable**.
- **Python:** **Ctrl+H**: find `streak`, replace with `combo`, **Replace all**.

Which was easier? (Blocks might win this one! That's fine: it's good at some things.)

### Sparkle
Shake it, and 100 random LEDs flicker on and off, really fast, like sparkles.
- **Blocks:** **on shake** → **repeat** 100 times: **toggle x** (**pick random** 0 to 4) **y** (**pick random** 0 to 4) (in **Led**, under **more**), then **pause** 20.
- **Python:**

```python
def on_gesture_shake():
    for i in range(100):
        led.toggle(randint(0, 4), randint(0, 4))
        basic.pause(20)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

Test it: click **SHAKE** on the simulator. Now make it 500 sparkles, twice as fast. Which one did you change quicker?

### Your own job
Invent a job you think Python would win, or one where you think Blocks would. Try it both ways with your partner. Were you right?

---

Back to [Week 4's page](../week_4.md).
