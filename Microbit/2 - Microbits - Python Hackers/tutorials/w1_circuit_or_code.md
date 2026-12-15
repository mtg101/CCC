# Week 1 · micro:bits: Python Hackers
## Circuit or code? Finding the problem
Use your crossing. MakeCode: https://makecode.microbit.org/

![Circuit or code? First run it in the simulator: if the pin lights up there but not for real, the code's fine, so check the circuit. Then download the blink program to that pin: if it blinks, the circuit's fine, so check your code.](../ideas/circuit_or_code.png)

When something doesn't work, there are two places the bug can be: the **circuit** or the **code**. Find out which before you change anything, or you might "fix" the bit that was right.
1. **Is the code right? Use the simulator.** It draws the micro:bit's pins, and lights up each one your code switches on. Pin lights up in the simulator but your LED doesn't? The code's fine: it's the circuit.
2. **Is the circuit right? Use code you know works.** Go back to the Start here step's blink program, change `P0` to the pin of the LED that won't light, and [download it](../week_1.md#download-it-to-your-microbit). It blinks? The circuit's fine: it's your code. Still dark? It's the circuit: flip the LED, then check every leg and wire against the diagram, hole by hole.
3. **What does the micro:bit see?** For the button, add this line inside `on_forever`:

   ```python
       serial.write_value("button", pins.digital_read_pin(DigitalPin.P8))
   ```

   [Download it](../week_1.md#download-it-to-your-microbit), leave the cable in, and click **Show data** (the **Device** one, for your real micro:bit) under the simulator. A graph appears: press the button and watch it drop from 1 to 0. No change? The button's not wired to pin 8 and 0V. (This is the same idea as `print` in Blocks to Python: make the program tell you what it's doing.)

Programmers call this **debugging**, and it's most of the job. The trick is the same every time: don't guess, **test one thing at a time**.

---

Done? Go back to the tab with [Week 1's page](../week_1.md) for the next one: [a knob that mixes colours](w1_knob.md).
