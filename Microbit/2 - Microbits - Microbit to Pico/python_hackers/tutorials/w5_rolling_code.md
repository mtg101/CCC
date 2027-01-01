# Week 5 · micro:bits: Python Hackers
## A rolling code
Keep your robot, remote and Eve. The Python editor: https://python.microbit.org/

![A rolling code: the remote sends F1, F2, F3, a new message every time, and the robot remembers the last one. When Eve replays F2, it's been used already, and the robot stays put.](../../ideas/rolling_code.png)

Car key fobs beat replay attacks with a **rolling code**: every press sends a **different** message, and the car never accepts the same one twice. Make the remote count its presses:

```python
from microbit import *
import radio

radio.on()
radio.config(group=7)
count = 0

while True:
    if button_a.was_pressed():
        count = count + 1
        radio.send("F" + str(count))
```

The robot remembers the last number it obeyed, and only obeys a **higher** one (up to 5 higher, in case the remote was pressed while the robot was out of range). Change the robot's loop to this:

```python
last = 0

while True:
    message = radio.receive()
    for i in range(1, 6):
        if message == "F" + str(last + i):
            last = last + i
            forward()
            break
```

`break` stops the `for` loop early: it's driven forward, so there's no need to check the other numbers.

Now Eve replays `F3`, and the robot's already had `F3`: nothing happens. Replay attack beaten! But:
- **Look at the pattern** Eve's heard: `F1`, `F2`, `F3`… Can Eve guess the next one? Try it: change Eve's code to send `"F" + str(...)`. **A code anyone can guess isn't much better.** Real car keys make the next code with a secret formula, so it looks random ([Challenge 3](w5_challenges.md#challenges)).
- **Switch the robot off, and on again.** What's `last` now? Can Eve replay an old code again? Real cars keep their number safe when the power goes off.

---

Done? Go back to the tab with [Week 5's page](../week_5.md), for the last one: hack the classroom TV, all together.
