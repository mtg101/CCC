# Week 6 · micro:bits: Python Hackers
## Build it one part at a time
The Python editor: https://python.microbit.org/

![An example of a finished build, the intruder alarm: the screen on pins 19 and 20, the PIR motion sensor in f3 to f5 on pin 8, and the door sensor on pin 12 (jumper wires in f9 and f13, crocodile leads to its two wires, its magnet beside it), all powered from the plus and minus lines. Build yours one part at a time, testing each before you add the next.](../diagrams/alarm_oled.png)

Start from [the starter](../drivers/hackers.hex) (**Open...**, `hackers.hex`, **Confirm**): the screen, infrared and card reader need its drivers. Don't build everything and then hope! Add **one part**, write the code just for that part, and test it. When it works, add the next. One of you builds, the other types, then swap for the next part.

**Make each part its own function**, like `who()` and `add_to_log()`. Then the main code reads like your plan. When it's done, run your test table, every row.

### The parts, and their pins
Each part's name links to where to buy one, to build it at home.

| Part | Pins | Wiring diagram | Code |
|---|---|---|---|
| [LEDs](../BOM.md#2-lights-and-resistors) (traffic lights) | 0, 1, 2 | [Week 1](../diagrams/traffic_lights.png) | none |
| A [button](../BOM.md#3-buttons-and-a-knob) | 8 | [Week 1](../diagrams/crossing.png) | none |
| [Knob](../BOM.md#3-buttons-and-a-knob) | 1 | [Week 1](../diagrams/rgb_knob.png) | none |
| [RGB LED](../BOM.md#2-lights-and-resistors) | 13, 14, 15 | [Week 1](../diagrams/rgb_knob.png) | none |
| [Screen](../BOM.md#4-the-screen) | 19 and 20 | [Week 2](../diagrams/oled.png) (or from the + and − lines: [Week 3](../diagrams/ir_oled.png)) | `import oled` |
| Controller (4 [buttons](../BOM.md#3-buttons-and-a-knob)) | 13, 14, 15, 16 | [Week 2](../diagrams/controller.png) | none |
| [Distance sensor](../BOM.md#5-sensors) | 1 (TRIG) and 2 (ECHO) | [Week 4's tripwire](../diagrams/distance_oled.png) | Week 2's `distance()` |
| [PIR](../BOM.md#5-sensors) (motion) | 8 | [Week 4](../diagrams/door_alarm.png) (without the card reader: [this one](../diagrams/alarm_oled.png); on its own: [this one](../diagrams/pir_oled.png)) | none |
| [Door sensor and its magnet](../KIT.md#from-blocks-to-pythons-kit) (its leads on crocodile clips, onto jumper wires) | 12 | [Week 4](../diagrams/door_alarm.png) (without the card reader: [this one](../diagrams/alarm_oled.png); on its own: [this one](../diagrams/reed_oled.png)) | none |
| [Card reader](../BOM.md#6-the-card-reader) | 13, 14, 15, 16 | [Week 4](../diagrams/rfid_oled.png) | `import cards` |
| [Infrared receiver](../BOM.md#7-infrared) | 8 | [Week 3](../diagrams/ir_oled.png) | `import ir` |
| [Infrared LED](../BOM.md#7-infrared) | 0 | [Week 3](../diagrams/ir_oled.png) | `import ir` |
| [Light strip](../KIT.md#from-blocks-to-pythons-kit) (a flashing alarm light) | 0 | [this diagram](../diagrams/strip_distance.png) | `import neopixel` |

**Two parts on the same pin?** Move one:
- The **card reader** can't move: its driver always uses pins 13 to 16. Move the other part. (So the card reader and the controller can't both be in one vault: pick one, or use **A** and **B** for a PIN.)
- The **knob** has to stay on pin **0, 1 or 2**: of the free pins, only those can read a number from 0 to 1023. The **infrared LED** stays on 0, and so does the **light strip**: pick one of them.
- The **infrared receiver**, the **PIR** and Week 1's **crossing button** all use pin 8 in their weeks: move one (the infrared receiver's driver uses pin 8, so move the others).
- Everything else can go on any free pin from **0, 1, 2, 8, 12, 13, 14, 15** and **16**: wire it there, and change the pin in your code to match. (The other pins are busy with the micro:bit's own lights and buttons.)
- **Power:** lots of parts need 3V and 0V. Join 3V to the **+ line** and 0V to the **− line** once, then take power from the lines, like Week 3 onwards.
- **The light strip** runs from the micro:bit's 3V: keep its brightness at 40 or less.
- **Sounds:** keep `pin=None` in every `music.pitch`, or the sound comes out of pin 0 too, and upsets the infrared LED or the strip.

### When it doesn't work
It won't, at first: that's normal, even for professionals. Don't guess. Use what you've learned:
- **Circuit or code?** (Week 1.) Does the part work with a tiny program that only tests that part? Then it's your code.
- **Make it tell you.** `print` it, and click **Show serial** (cable in), or show a number on the screen. Your log helps here too.
- **Go back a step.** It worked before you added the last part? The bug is in the last part. That's why you build one part at a time.
- **Explain it to your partner,** line by line. Halfway through, you'll often spot it yourselves.

---

Done? Go back to the tab with [Week 6's page](../week_6.md) for the next one: [break in](w6_break_in.md).
