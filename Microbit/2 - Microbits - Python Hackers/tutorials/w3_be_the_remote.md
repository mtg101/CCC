# Week 3 · micro:bits: Python Hackers
## Be the remote
The Python editor: https://python.microbit.org/

![Step 3 of 3: the infrared LED with its long leg in h3 and short leg in h4, pin 0 to j3, and a 220 ohm resistor from i4 to the minus line.](../diagrams/ir_oled_step3.png)

The other part on your breadboard is an **infrared LED**: it looks like a normal LED, but its light is invisible.

1. **Build:** its long leg in **h3**, short leg in **h4**. Pin **0** → **j3**, and a resistor from your box (220 Ω, red, red, brown, like Week 1's) from **i4** → the **− line**. Like Week 1's LED.

2. **Code:** add this at the end of your loop (inside it), with a code from **your** table:

```python
    if button_a.was_pressed():
        ir.send("0x00FF30CF")
```

3. Point your breadboard at the **next pair's** receiver (close: it's not as bright as a real remote), and press **A**. Their micro:bit does whatever that button does on their remote. Your micro:bit **is** a remote now!
4. Check with the phone camera: does your infrared LED flash when you press **A**?

Inside each flash, the infrared LED flickers 38,000 times a second. The receiver only listens for that flicker, so sunlight and lamps don't set it off. `ir.send()` makes the code's flashes: a long one to start, then 32 short ones, with a short gap after each for a 0 and a long gap for a 1 ([how the driver does it](../drivers/ir.py)).

---

Done? Go back to the tab with [Week 3's page](../week_3.md) for the next one: [record and replay](w3_record_replay.md).
