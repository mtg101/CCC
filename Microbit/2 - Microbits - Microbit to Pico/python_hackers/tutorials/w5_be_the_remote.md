# Week 5 · micro:bits: Python Hackers
## Be the remote
The Python editor: https://python.microbit.org/

**You need:** an [infrared LED](../BOM.md#6-infrared) and a [resistor](../BOM.md#2-lights-and-resistors), and a [jumper wire](../BOM.md#1-the-board-and-wires). Each part links to where to buy one, to build it at home.

Your breadboard keeps the screen and the infrared receiver from [this week's page](../week_5.md) (its build steps 1 and 2), and gets one more part, the infrared LED: the third build step, after that page's two.

![Step 3 of 3, the infrared LED added to this week's circuit: its long leg in h3 and short leg in h4, pin 0 to j3, and a 220 ohm resistor from i4 to the minus line. The screen and receiver wires from steps 1 and 2 are faded: they're already in.](../../diagrams/ir_oled_step3.png)

The other part on your breadboard is an **infrared LED**: it looks like a normal LED, but its light is invisible.

1. **Build:** its long leg in **h3**, short leg in **h4**. Pin **0** → **j3**, and a resistor from your box (220 Ω, red, red, brown, like Week 1's) from **i4** → the **− line**. Like Week 1's LED.

2. **Code:** add this at the end of your loop (inside it), with the **ON** and **OFF** codes from **your** table:

```python
    if button_a.was_pressed():
        ir.send("0x00F7C03F")
    if button_b.was_pressed():
        ir.send("0x00F740BF")
```

3. Point your breadboard's infrared LED at the light strip's little black receiver box (close: it's not as bright as a real remote), and press **A**. The strip switches on! Press **B**: off. Your micro:bit **is** the strip's remote now.
4. Add a colour: make the logo (`pin_logo.is_touched()`) send a colour button's code.
5. Nothing happens? Check with the phone camera: does your infrared LED flash when you press **A**? Then check the code against your table, letter by letter.

Inside each flash, the infrared LED flickers 38,000 times a second. The receiver only listens for that flicker, so sunlight and lamps don't set it off. `ir.send()` makes the code's flashes: a long one to start, then 32 short ones, with a short gap after each for a 0 and a long gap for a 1 ([how the driver does it](../../drivers/ir.py)).

---

Done? Go back to the tab with [Week 5's page](../week_5.md) for the next one: [record and replay](w5_record_replay.md).
