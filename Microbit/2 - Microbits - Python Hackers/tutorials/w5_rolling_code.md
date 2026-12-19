# Week 5 · micro:bits: Python Hackers
## A rolling code
Keep your door, key fob and spy. The Python editor: https://python.microbit.org/

![A rolling code: the key fob sends open1, open2, open3, a new message each press, and the door remembers the last one. When Eve replays open2, the door says no: it's been used already.](../ideas/rolling_code.png)

Car key fobs beat replay attacks with a **rolling code**: every press sends a **different** message, and the car never accepts the same one twice. The fob counts its presses:

```python
from microbit import *
import radio

radio.on()
radio.config(group=7)
count = 0

while True:
    if button_a.was_pressed():
        count = count + 1
        radio.send("open" + str(count))
```

The door remembers the last number it accepted, and only opens for a **higher** one (up to 5 higher, in case the fob was pressed while out of range). Change its loop to this:

```python
last = 0

while True:
    message = radio.receive()
    for i in range(1, 6):
        if message == "open" + str(last + i):
            last = last + i
            open_door()
            break
```

`break` stops the `for` loop early: the door's opened, so there's no need to check the other numbers.

Now the spy replays `open3`, and the door's already had `open3`: nothing happens. Replay attack beaten! But:
- **Look at the pattern** the spy's heard: `open1`, `open2`, `open3`… Can the spy guess the next one? Try it: change the spy's code to send `"open" + str(...)`. **A code anyone can guess isn't much better.** Real fobs make the next code with a secret formula, so it looks random ([Challenge 3](w5_challenges.md#challenges)).
- **Unplug the door, and plug it back in.** What's `last` now? Can the spy replay an old code again? Real doors keep their number safe when the power goes off.

---

Done? Go back to the tab with [Week 5's page](../week_5.md) for the next one: [secret messages](w5_secret_messages.md).
