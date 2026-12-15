# Week 6 · micro:bits: Python Hackers
## Plan your vault (10 minutes)
Together, on paper, before you build anything. MakeCode: https://makecode.microbit.org/

![One vault a pair could build: Week 4's card reader door, with the PIR and the reed switch as its alarm.](../diagrams/door_alarm.png)

Your vault guards a **secret**: a word that shows on the screen only when someone gets in properly. Pick a way in, and at least one defence, from what you've built (or invent your own):

| Way in | Defences you could add |
|---|---|
| A code on buttons (Week 4's safe, or the controller as a keypad) | Lock out after 3 wrong tries; don't show the code as it's typed; a longer code |
| A swipe card (Week 4's door) | Two-factor: card **and** a PIN; three strikes; log every swipe |
| A radio key fob (Week 5's door) | A rolling code; lock out the spy; only open for a strong signal; scramble its messages |
| An infrared remote (Week 3): one button's code opens it | A code of several buttons in a row; lock out wrong codes (but anyone who records it can replay it: can you fix that?) |
| A combination dial: the knob (Week 1), like a real safe (the code's below) | Don't beep when a number's right; more numbers; a lockout |
| A secret knock: the micro:bit's microphone (`input.sound_level()`) hears a pattern of knocks | Check the gaps between knocks too, not just how many |
| A secret move: tilt the micro:bit in a pattern (`input.on_gesture`, like logo up, then shake) | A longer pattern; a lockout |
| Any of these, plus an alarm (Week 4) | The reed switch on the vault's lid, or the PIR watching it, sets off a siren |

**Every vault keeps a log** (Week 4's `add_to_log`): every try, right or wrong, with the time. A real blue team watches its logs, so it knows how it was attacked.

**A combination dial, to start from:** the knob on pin 1 ([its wiring](../diagrams/knob.png): you don't need the LED) picks a number from 0 to 9, shown on the micro:bit. Turn to each number of the code and press **A**. **B** shuts it again.

```python
combo = [3, 7, 2]
step = 0
opened = False

def dial():
    return pins.analog_read_pin(AnalogPin.P1) * 10 // 1024

def on_button_pressed_a():
    global step, opened
    if dial() == combo[step]:
        step = step + 1
        music.play_tone(880, 100)
        if step == len(combo):
            opened = True
            music.play_tone(1047, 500)
    else:
        step = 0
        music.play_tone(131, 300)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global step, opened
    opened = False
    step = 0
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_forever():
    if opened:
        basic.show_icon(IconNames.YES)
    else:
        basic.show_number(dial())
basic.forever(on_forever)
```

It has a hole on purpose: can you spot it? (Listen to it.)

Write down together:
1. **What it does**, in one sentence.
2. **Which parts**, and **which pins** (see [the parts, and their pins](w6_build.md#the-parts-and-their-pins): two parts can't use the same pin).
3. **Your test table:** one row for each thing it should do, and each thing it should stop. "Wrong code three times → locked for 30 seconds, and the log says so."

Show your plan to an assistant.

---

Done? Go back to the tab with [Week 6's page](../week_6.md) for the next one: [build it one part at a time](w6_build.md).
