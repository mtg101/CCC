# Week 4 · micro:bits: Python Hackers
## Add a burglar alarm, and test it
Keep the card reader in, and add two sensors. MakeCode: https://makecode.microbit.org/

![The finished alarmed door: the card reader and the screen, the PIR motion sensor in f16 to f18 on pin 8, and the reed switch lying along row i on pin 12.](../diagrams/door_alarm.png)

A **PIR** (passive infrared) sensor sees the warmth of a moving body: it's the thing in the corner of a room that turns the lights on, or sets off the alarm. A **reed switch** is two thin metal strips in a glass tube: bring a magnet close and they snap together, like a button pressed by a magnet. Real burglar alarms have one on every door and window, with the magnet on the door.

Now your card turns the alarm **on** as you leave, and **off** as you come in.

1. **The PIR:** its three pins in **f16** to **f18**, right next to the card reader (read the labels: VCC, OUT, GND here). The **+ line** → **j16**, pin **8** → **j17**, **j18** → the **− line**.

   ![Step 1 of 2: the card reader and the screen as before. The PIR's three pins in f16 to f18 (VCC, OUT, GND), next to the card reader: the plus line to j16, pin 8 to j17, and j18 to the minus line.](../diagrams/door_alarm_step1.png)

2. **The reed switch:** its legs in **i19** and **i23**, lying along row **i** (row f has no room). **Careful: the glass is thin.** Bend the legs gently, near the ends, not at the glass. Pin **12** → **j19**, **j23** → the **− line**.

   ![Step 2 of 2: the reed switch lying along row i, its legs in i19 and i23: pin 12 to j19, and j23 to the minus line. This is the finished alarmed door.](../diagrams/door_alarm_step2.png)

3. **Code:** add these near the top:

```python
pins.set_pull(DigitalPin.P12, PinPullMode.PULL_UP)
mode = "OFF"

def door_open():
    return pins.digital_read_pin(DigitalPin.P12) == 1

def someone_moving():
    return pins.digital_read_pin(DigitalPin.P8) == 1
```

4. In `on_forever`, add `global mode` as its first line, and change the `if` so a card turns the alarm on or off:

```python
    if name == "":
        add_to_log("DENIED " + str(card))
        OLED.write_string_new_line("ACCESS DENIED")
        music.play_tone(131, 600)
    elif mode == "OFF":
        mode = "ARMED"
        add_to_log("ARMED by " + name)
        OLED.write_string_new_line("Alarm on. Bye, " + name)
    else:
        mode = "OFF"
        add_to_log("OFF by " + name)
        OLED.write_string_new_line("Welcome, " + name + "!")
        music.play_tone(1047, 200)
```

5. And a **second** forever loop, at the bottom, that watches the sensors:

```python
def watch():
    global mode
    if mode == "ARMED" and (door_open() or someone_moving()):
        mode = "ALARM"
        if door_open():
            add_to_log("ALARM: door")
        else:
            add_to_log("ALARM: movement")
        OLED.clear()
        OLED.write_string_new_line("INTRUDER!")
    if mode == "ALARM":
        music.play_tone(880, 300)
        music.play_tone(587, 300)
    else:
        basic.pause(100)
basic.forever(watch)
```

- **Two forevers run side by side:** one waits for a card, the other watches the sensors. That's how the alarm can go off while the card reader's waiting.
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
