# Week 4 · micro:bits: Blocks to Python
## Find the bugs, with the debugger
Watch your code run one line at a time, then use that to catch two bugs. Both of you in **Python**, in MakeCode: https://makecode.microbit.org/ (the switch at the top: if it says **JavaScript**, click the arrow ▾ and pick **Python**).

![MakeCode's debugger: its buttons above the code, a red dot (a breakpoint) by a line number, and the Variables panel.](../images/week_4/debugger.png)

When code runs but does the wrong thing, it helps to slow it right down. MakeCode has a **debugger**: a tool that runs your code **one line at a time**, and shows you what's in every variable as it goes. You're in charge of when it moves on.

### Watch a loop run, step by step
1. Open the first loop from [Loops and lists](w4_loops_and_lists.md), the one that lights the middle row (`for x in range(5):`). Not got it? Type its three lines in a **[New Project](https://makecode.microbit.org/)**.
2. Click the **bug button** under the simulator. The debugger's buttons appear above your code, and a **Variables** panel.
3. Add a **breakpoint**, a place where the code will stop and wait: click just to the left of the line number of `led.plot(x, 2)`. A red dot appears.
4. Click the green **restart** arrows in the debugger's buttons above your code (the simulator's own restart is greyed out while you're debugging): the code runs again from the top, and stops at the red dot. That line is highlighted: it's the next one to run. The **Variables** panel shows `x` is 0.
5. **Predict first:** `x` is 0 now. What's the biggest number you think it'll get to? Click **Step over**: one line runs, and the highlight moves on. Keep clicking. Watch `x` go up, and the lights come on one at a time.

**Step over or step into?** When the highlighted line uses a `def` of your own, **Step into** goes inside it, one line at a time. **Step over** runs the whole thing in one go and stops on the next line. **Continue** runs until the next red dot. To stop debugging, click the **bug button** again.

### Now find two bugs
This should be a dice: shake it for a number from **1 to 6**, and press **A** for a smile. But it has **two bugs**, and neither gets a red squiggle. Both of you copy it into a **[New Project](https://makecode.microbit.org/)**. Read it first: can you spot them? Then test it.

```python
def on_gesture_shake():
    roll = randint(0, 5)
    basic.show_number(roll)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)

def on_button_pressed_a():
    basic.show_icon(IconNames.HAPPY)
input.on_button_pressed(Button.B, on_button_pressed_a)
```

**Use the debugger:** put a red dot on the `show_number` line, click the green **restart** arrows, then click **SHAKE**. When it stops, look at `roll` in **Variables**, then click **Continue** and shake again. Do it a few times. Is it always a number a dice could roll? Then press A, and B. Which one smiles?

Fix both bugs, and test it again.

---

Done? Go back to the tab with [Week 4's page](../week_4.md) for this week's big project: [Copy me, a memory game](w4_copy_me.md).
