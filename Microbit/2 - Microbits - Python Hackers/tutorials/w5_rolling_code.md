# Week 5 · micro:bits: Python Hackers
## A rolling code
Keep your door, key fob and spy. MakeCode: https://makecode.microbit.org/

![A rolling code: the key fob sends open1, open2, open3, a new message each press, and the door remembers the last one. When Eve replays open2, the door says no: it's been used already.](../ideas/rolling_code.png)

Car key fobs beat replay attacks with a **rolling code**: every press sends a **different** message, and the car never accepts the same one twice. The fob counts its presses:

```python
radio.set_group(7)
count = 0

def on_button_pressed_a():
    global count
    count = count + 1
    radio.send_string("open" + str(count))
input.on_button_pressed(Button.A, on_button_pressed_a)
```

The door remembers the last number it accepted, and only opens for a **higher** one (up to 5 higher, in case the fob was pressed while out of range):

```python
last = 0

def on_received_string(receivedString):
    global last
    for i in range(1, 6):
        if receivedString == "open" + str(last + i):
            last = last + i
            open_door()
            return
radio.on_received_string(on_received_string)
```

Now the spy replays `open3`, and the door's already had `open3`: nothing happens. Replay attack beaten! But:
- **Look at the pattern** the spy's heard: `open1`, `open2`, `open3`… Can the spy guess the next one? Try it: change the spy's code to send `"open" + str(...)`. **A code anyone can guess isn't much better.** Real fobs make the next code with a secret formula, so it looks random ([Challenge 3](w5_challenges.md#challenges)).
- **Unplug the door, and plug it back in.** What's `last` now? Can the spy replay an old code again? Real doors keep their number safe when the power goes off.

---

Done? Go back to the tab with [Week 5's page](../week_5.md) for the next one: [secret messages](w5_secret_messages.md).
