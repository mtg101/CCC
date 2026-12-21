# Week 4 · micro:bits: Python Hackers
## Add a burglar alarm, and test it
Keep the card reader in, and add two sensors. The Python editor: https://python.microbit.org/

**You need:** a [PIR motion sensor](../BOM.md#5-sensors), a [door sensor with its magnet, and 2 crocodile leads](../KIT.md#from-blocks-to-pythons-kit) (the ones from Blocks to Python), and [jumper wires](../BOM.md#1-the-board-and-wires), 2 of them male-to-male. Each part links to where to buy one, to build it at home.

![The finished alarmed door: the card reader and the screen, the PIR motion sensor in f16 to f18 on pin 8, and the door sensor on pin 12: a jumper wire in i19 and one in i23, each with a crocodile clip on its end holding one of the sensor's leads, and its magnet beside it.](../diagrams/door_alarm.png)

A **PIR** (passive infrared) sensor sees the warmth of a moving body: it's the thing in the corner of a room that turns the lights on, or sets off the alarm. The **door sensor** (the one from Blocks to Python) is a real burglar alarm's: two plastic blocks. Inside one is a **reed switch**, two thin metal strips that snap together when a magnet comes close, like a button pressed by a magnet; the other block is the magnet. Real alarms have one on every door and window: the sensor on the frame, the magnet on the door.

Now your card turns the alarm **on** as you leave, and **off** as you come in.

1. **The PIR:** its three pins in **f16** to **f18**, right next to the card reader (read the labels: VCC, OUT, GND here). The **+ line** → **j16**, pin **8** → **j17**, **j18** → the **− line**.

   ![Step 1 of 2: the card reader and the screen as before. The PIR's three pins in f16 to f18 (VCC, OUT, GND), next to the card reader: the plus line to j16, pin 8 to j17, and j18 to the minus line.](../diagrams/door_alarm_step1.png)

2. **The door sensor:** its leads end in bare wire, which won't stay in a breadboard, so push a **male-to-male jumper wire** into **i19** and another into **i23**, in row **i** (row f has no room). Clip a **crocodile clip** onto each lead's bare end, and the other end of each crocodile lead onto a jumper's free end (either lead to either jumper). Pin **12** → **j19**, **j23** → the **− line**. Put the magnet block against the sensor block: that's the door shut.

   ![Step 2 of 2: jumper wires in i19 and i23, each with a crocodile clip on its end holding one of the door sensor's leads, its magnet block beside it: pin 12 to j19, and j23 to the minus line. This is the finished alarmed door.](../diagrams/door_alarm_step2.png)

3. **Code:** add these near the top, under the imports:

```python
pin12.set_pull(pin12.PULL_UP)
mode = "OFF"

def door_open():
    return pin12.read_digital() == 1

def someone_moving():
    return pin8.read_digital() == 1
```

4. In `swipe()`, add `global mode` as its first line, and change the `if` so a card turns the alarm on or off:

```python
    if name == "":
        add_to_log("DENIED " + str(card))
        oled.text("ACCESS DENIED", 0, 0)
        oled.show()
        music.pitch(131, 600, pin=None)
    elif mode == "OFF":
        mode = "ARMED"
        add_to_log("ARMED by " + name)
        oled.text("Alarm on. Bye, " + name, 0, 0)
        oled.show()
    else:
        mode = "OFF"
        add_to_log("OFF by " + name)
        oled.text("Welcome, " + name + "!", 0, 0)
        oled.show()
        music.pitch(1047, 200, pin=None)
```

5. And a function that watches the sensors, above the loop. Then add `watch()` as the last line inside the loop, so it runs every time round:

```python
def watch():
    global mode
    if mode == "ARMED" and (door_open() or someone_moving()):
        mode = "ALARM"
        if door_open():
            add_to_log("ALARM: door")
        else:
            add_to_log("ALARM: movement")
        oled.clear()
        oled.text("INTRUDER!", 0, 0, size=2)
        oled.show()
    if mode == "ALARM":
        music.pitch(880, 300, pin=None)
        music.pitch(587, 300, pin=None)
```

- **One loop, two jobs:** each time round, it asks the card reader "any card?", then checks the sensors, ten times a second. Neither job ever waits for the other, so the alarm can go off while nobody's swiping.
- The alarm has **modes**: OFF, ARMED (watching) and ALARM (going off). A variable remembers which.
- `door_open()` and `someone_moving()` **return** True or False, so the `if` reads like a sentence: "if it's armed, and the door's open or someone's moving".
- **Give the PIR 30 seconds** after you plug in: it's getting used to the room. And it sees **you**: after you swipe out, keep very still, or point it away. Real alarms give you time to leave ([Challenge 3](w4_challenges.md#challenges)).

### Test it: a test table
White-hat hackers don't hope their alarm works: they **test every way in**. Copy this onto paper, add your own rows, and tick each one:

| Do this | It should | Did it? |
|---|---|---|
| Swipe a card that's not on the list | ACCESS DENIED, in the log | |
| Swipe Ada's card | "Alarm on", and the log says "ARMED by Ada" | |
| Keep still, magnet on the door | Stay quiet | |
| Take the magnet away | Siren, INTRUDER!, and "ALARM: door" in the log | |
| Swipe Ada's card | Welcome, quiet, and "OFF by Ada" | |
| Wave while it's off | Nothing | |
| Touch the logo | The last 3 log entries | |

Then **swap with your partner**: one of you is the burglar. Can you get past the alarm without setting it off? (Try very slowly, or from the side.) Every way in that works is a **hole**: write it down, and think how you'd fix it.

---

Done? Go back to the tab with [Week 4's page](../week_4.md) for the next one: [fool the sensors](w4_fool_the_sensors.md).
