# Week 6 · micro:bits: Python Hackers
## Build it one part at a time
MakeCode: https://makecode.microbit.org/

![One part at a time: the screen, then the PIR and the reed switch, from the plus and minus lines. Test each part before you add the next.](../diagrams/alarm_oled.png)

Don't build everything and then hope! Add **one part**, write the code just for that part, and test it. When it works, add the next. One of you builds, the other types, then swap for the next part.

**Make each part its own function**, like `who()` and `add_to_log()`. Then the main code reads like your plan. When it's done, run your test table, every row.

### The parts, and their pins
| Part | Pins | Wiring diagram | Extension |
|---|---|---|---|
| LEDs (traffic lights) | 0, 1, 2 | [Week 1](../diagrams/traffic_lights.png) | none |
| A button | 8 | [Week 1](../diagrams/crossing.png) | none |
| Knob | 1 | [Week 1](../diagrams/rgb_knob.png) | none |
| RGB LED | 13, 14, 15 | [Week 1](../diagrams/rgb_knob.png) | none |
| Screen | 19 and 20 | [Week 2](../diagrams/oled.png) (or from the + and − lines: [Week 3](../diagrams/ir_oled.png)) | **SSD1306_OLED** |
| Controller (4 buttons) | 13, 14, 15, 16 | [Week 2](../diagrams/controller.png) | none |
| Distance sensor | 1 (TRIG) and 2 (ECHO) | [Week 4's tripwire](../diagrams/distance_oled.png) | **sonar** |
| PIR (motion) | 8 | [Week 4](../diagrams/door_alarm.png) (without the card reader: [this one](../diagrams/alarm_oled.png); on its own: [this one](../diagrams/pir_oled.png)) | none |
| Reed switch (door) | 12 | [Week 4](../diagrams/door_alarm.png) (without the card reader: [this one](../diagrams/alarm_oled.png); on its own: [this one](../diagrams/reed_oled.png)) | none |
| Card reader | 13, 14, 15, 16 | [Week 4](../diagrams/rfid_oled.png) | **MFRC522** |
| Infrared receiver | 8 | [Week 3](../diagrams/ir_oled.png) | **makerbit-ir-receiver** |
| Infrared LED | 0 (must be 0, 1 or 2) | [Week 3](../diagrams/ir_oled.png) | **makerbit-ir-transmitter** |
| Light strip (a flashing alarm light) | 0 | [this diagram](../diagrams/strip_distance.png) | **neopixel** |

**Two parts on the same pin?** Move one:
- The **card reader** can't move: its extension always uses pins 13 to 16. Move the other part. (So the card reader and the controller can't both be in one vault: pick one, or use **A** and **B** for a PIN.)
- The **knob** has to stay on pin **0, 1 or 2**: of the free pins, only those can read a number from 0 to 1023. Keep the **infrared LED** on 0, 1 or 2 as well.
- The **infrared receiver**, the **PIR** and Week 1's **crossing button** all use pin 8 in their weeks: move one.
- Everything else can go on any free pin from **0, 1, 2, 8, 12, 13, 14, 15** and **16**: wire it there, and change the pin in your code to match. (The other pins are busy with the micro:bit's own lights and buttons.)
- **Power:** lots of parts need 3V and 0V. Join 3V to the **+ line** and 0V to the **− line** once, then take power from the lines, like Week 3 onwards.
- **The light strip** runs from the micro:bit's 3V: keep its brightness at 40 or less.

### When it doesn't work
It won't, at first: that's normal, even for professionals. Don't guess. Use what you've learned:
- **Circuit or code?** (Week 1.) Does the part work with a tiny program that only tests that part? Then it's your code.
- **Make it tell you.** `serial.write_line` and **Show data**, or show a number on the screen. Your log helps here too.
- **Go back a step.** It worked before you added the last part? The bug is in the last part. That's why you build one part at a time.
- **Explain it to your partner,** line by line. Halfway through, you'll often spot it yourselves.

---

Done? Go back to the tab with [Week 6's page](../week_6.md) for the next one: [break in](w6_break_in.md).
