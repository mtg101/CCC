# Week 1 · micro:bits: Python Hackers
## Circuit or code? Finding the problem
Use your crossing. The Python editor: https://python.microbit.org/

![Circuit or code? First make the code tell you what it's doing: if it says the pin's on but the LED isn't lit, the code's fine, so check the circuit. Then send the blink program to that pin: if it blinks, the circuit's fine, so check your code.](../ideas/circuit_or_code.png)

When something doesn't work, there are two places the bug can be: the **circuit** or the **code**. Find out which before you change anything, or you might "fix" the bit that was right.
1. **Is the code right? Make it tell you.** Add a `print` as the first line inside `lights`:

   ```python
       print(red, amber, green)
   ```

   Run it in the simulator and click **Show serial** under it: every change of the lights shows up as three numbers, like `1 0 0`. The numbers are right, but your LED doesn't do it? The code's fine: it's the circuit.
2. **Is the circuit right? Use code you know works.** Go back to the Start here step's blink program, change `pin0` to the pin of the LED that won't light, and [send it](../week_1.md#send-it-to-your-microbit). It blinks? The circuit's fine: it's your code. Still dark? It's the circuit: flip the LED, then check every leg and wire against the diagram, hole by hole.
3. **What does the micro:bit see?** For the button, add this line inside the loop:

   ```python
       print("button", pin8.read_digital())
   ```

   [Send it](../week_1.md#send-it-to-your-microbit), leave the cable in, and click **Show serial**: what your real micro:bit prints appears there. Press the button and watch it go from 1 to 0. No change? The button's not wired to pin 8 and 0V. (This is the same `print` as in Blocks to Python: make the program tell you what it's doing.)

Programmers call this **debugging**, and it's most of the job. The trick is the same every time: don't guess, **test one thing at a time**.

---

Done? Go back to the tab with [Week 1's page](../week_1.md) for the next one: [a knob that mixes colours](w1_knob.md).
