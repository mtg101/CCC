# Week 6 · micro:bits: Python Hackers
## A burglar alarm, and test it
Your safe's code turns it on and off. The Python editor: https://python.microbit.org/

**You need:** a [PIR motion sensor](../BOM.md#5-sensors), a [door sensor with its magnet, and 2 crocodile leads](../KIT.md#from-blocks-to-pythons-kit) (the ones from Blocks to Python), the [screen](../BOM.md#4-the-screen), and [jumper wires](../BOM.md#1-the-board-and-wires), 2 of them male-to-male. Each part links to where to buy one, to build it at home.

![The finished burglar alarm: the PIR motion sensor in f3 to f5 on pin 8, the door sensor on pin 12 (a jumper wire in f9 and one in f13, each with a crocodile clip on its end holding one of the sensor's leads, its magnet beside it), and the screen on pins 19 and 20.](../../diagrams/alarm_oled.png)

A **PIR** (passive infrared) sensor sees the warmth of a moving body: it's the thing in the corner of a room that turns the lights on, or sets off the alarm. The **door sensor** (the one from Blocks to Python) is a real burglar alarm's: two plastic blocks. Inside one is a **reed switch**, two thin metal strips that snap together when a magnet comes close, like a button pressed by a magnet; the other block is the magnet. Real alarms have one on every door and window: the sensor on the frame, the magnet on the door.

### Build it
Start from last week's breadboard: take out the infrared receiver, the infrared LED and its resistor (and their wires), and keep the screen and its power on the + and − lines.

1. **The PIR:** its three pins in **f3** to **f5**, standing up, facing out (read the labels: VCC, OUT, GND here). The **+ line** → **j3**, pin **8** → **j4**, **j5** → the **− line**.

   ![Step 1 of 2: the screen and its power as before. The PIR's three pins in f3 to f5 (VCC, OUT, GND): the plus line to j3, pin 8 to j4, and j5 to the minus line.](../../diagrams/alarm_oled_step1.png)

2. **The door sensor:** its leads end in bare wire, which won't stay in a breadboard, so push a **male-to-male jumper wire** into **f9** and another into **f13**. Clip a **crocodile clip** onto each lead's bare end, and the other end of each crocodile lead onto a jumper's free end (either lead to either jumper). Pin **12** → **j9**, **j13** → the **− line**. Put the magnet block against the sensor block: that's the door shut.

   ![Step 2 of 2: jumper wires in f9 and f13, each with a crocodile clip on its end holding one of the door sensor's leads, its magnet block beside it: pin 12 to j9, and j13 to the minus line. This is the finished burglar alarm.](../../diagrams/alarm_oled_step2.png)

### Code it
Your safe's code, but now the right code switches the alarm **on** (ARMED) as you leave, and **off** when you come back. Start a new program from [the starter](../../drivers/hackers.hex):

```python
from microbit import *
import music
import oled

secret = "ABBA"
typed = ""
mode = "OFF"
pin12.set_pull(pin12.PULL_UP)

def door_open():
    return pin12.read_digital() == 1

def someone_moving():
    return pin8.read_digital() == 1

def say(words):
    oled.clear()
    oled.text(words, 0, 0, size=2)
    oled.show()

def press(letter):
    global typed, mode
    typed = typed + letter
    display.show(letter)
    sleep(300)
    display.clear()
    if len(typed) == len(secret):
        if typed != secret:
            say("WRONG CODE")
            music.pitch(131, 600, pin=None)
        elif mode == "OFF":
            mode = "ARMED"
            say("ARMED")
        else:
            mode = "OFF"
            say("OFF")
            music.pitch(1047, 200, pin=None)
        typed = ""

def watch():
    global mode
    if mode == "ARMED" and (door_open() or someone_moving()):
        mode = "ALARM"
        say("INTRUDER!")
    if mode == "ALARM":
        music.pitch(880, 300, pin=None)
        music.pitch(587, 300, pin=None)

say("OFF")
while True:
    if button_a.was_pressed():
        press("A")
    if button_b.was_pressed():
        press("B")
    watch()
    sleep(100)
```

[Send it](../week_6.md#send-it-to-your-microbit). Type your code: **ARMED**. Take the magnet away (the door opens): **INTRUDER!**, and a siren. Type your code again: **OFF**, and quiet.

- **One loop, two jobs:** each time round, it asks "any button pressed?", then checks the sensors, ten times a second. Neither job ever waits for the other, so the alarm can go off while nobody's typing.
- The alarm has **modes**: OFF, ARMED (watching) and ALARM (going off). A variable remembers which.
- `door_open()` and `someone_moving()` **return** True or False, so the `if` reads like a sentence: "if it's armed, and the door's open or someone's moving".
- `pin12.set_pull(pin12.PULL_UP)` is like Week 1's button: pin 12 reads 1, until the magnet closes the switch and joins it to 0V.
- **Give the PIR 30 seconds** after you plug in: it's getting used to the room. And it sees **you**: after you arm it, keep very still, or point it away. Real alarms give you time to leave ([Challenge 3](w6_challenges.md#challenges)).

### Test it: a test table
White-hat hackers don't hope their alarm works: they **test every way in**. Copy this onto paper, add your own rows, and tick each one:

| Do this | It should | Did it? |
|---|---|---|
| Type a wrong code | WRONG CODE, and stay OFF | |
| Type the right code | ARMED | |
| Keep still, magnet on the door | Stay quiet | |
| Take the magnet away | Siren, and INTRUDER! | |
| Type the right code | OFF, and quiet | |
| Wave while it's off | Nothing | |

Then **swap with your partner**: one of you is the burglar. Can you get past the alarm without setting it off? (Try very slowly, or from the side.) Can you get the code? Every way in that works is a **hole**: write it down, and think how you'd fix it.

---

Done? Go back to the tab with [Week 6's page](../week_6.md) for the next one: [fool the sensors](w6_fool_the_sensors.md).
