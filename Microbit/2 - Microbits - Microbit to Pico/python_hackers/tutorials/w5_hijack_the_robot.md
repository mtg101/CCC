# Week 5 · micro:bits: Python Hackers
## Hijack the robot
With another pair (an assistant says which), and your radio group. The Python editor: https://python.microbit.org/

![A replay attack: the robot's remote sends F, and the robot drives forward. Eve, the spy, hears it and copies it, then sends the same message herself, and the robot drives off again.](../../ideas/replay_attack.png)

You just copied an infrared remote. Radio remotes (car keys, garage doors, drones, toy robots) send their messages by radio instead: it goes through walls, and **anyone** nearby can hear it. Today one pair drives its robot by radio, and the other pair hijacks it. Then swap.

An assistant gives your two pairs a **radio group** number: put it in every `group=` below instead of 7. Only micro:bits in the same group hear each other, so you can't hijack another group's robot (and they can't hijack yours).

Three jobs. Security people call the spy **Eve** (she eavesdrops):
- **The robot (pair 1's spare micro:bit, in the robot):** it obeys radio messages: **F** for forward, **L** for left.
- **The remote (pair 1's breadboard micro:bit):** **A** sends F, **B** sends L.
- **Eve, the spy (pair 2's breadboard micro:bit, with the screen):** listens, and tries to drive the robot without the remote.

### The robot and its remote
**The robot** (from [the starter](../../drivers/hackers.hex), so the robot's driver is in it):

```python
from microbit import *
import radio
import robot

radio.on()
radio.config(group=7)

def forward():
    display.show(Image.ARROW_N)
    robot.drive(40, 40)
    sleep(500)
    robot.stop()
    display.clear()

def left():
    display.show(Image.ARROW_W)
    robot.drive(-40, 40)
    sleep(300)
    robot.stop()
    display.clear()

while True:
    message = radio.receive()
    if message == "F":
        forward()
    if message == "L":
        left()
```

**The remote:**

```python
from microbit import *
import radio

radio.on()
radio.config(group=7)

while True:
    if button_a.was_pressed():
        radio.send("F")
    if button_b.was_pressed():
        radio.send("L")
```

[Send them](../week_3.md#send-it-to-the-robot), robot on the floor, switched on. Press the remote's **A**: the robot drives forward a little. **B**: it turns left. Drive it round a box and back.

### Eve hijacks it
**Eve** shows every message she hears, remembers the last one, and **B** sends it again:

```python
from microbit import *
import radio
import oled

radio.on()
radio.config(group=7)
heard = ""

while True:
    message = radio.receive()
    if message:
        heard = message
        oled.clear()
        oled.text("Heard: " + message, 0, 0)
        oled.show()
    if button_b.was_pressed():
        radio.send(heard)
        oled.text("Sent it again!", 0, 20)
        oled.show()
```

1. Pair 1 drives the robot with the remote. Eve's screen says **Heard: F**. Now Eve knows the secret.
2. Eve presses **B**. **The robot drives off!** Eve never needed the remote: she recorded its message and played it back, a **replay attack**, just like the infrared one.
3. And the robot can't tell who sent it. Pretending to be someone else is called **spoofing**.

### A secret word
Fix the robot: it only obeys a secret word. Change the remote to send `"F swordfish"` (or your own secret, 29 letters at most), and the robot to check for it:

```python
    if message == "F swordfish":
```

Now Eve tries again. Did the secret word help? (Eve heard the secret word too, and replays it all the same.) **A secret that's shouted across the room isn't a secret.** Swap: pair 2's robot and remote, pair 1 is Eve.

---

Done? Go back to the tab with [Week 5's page](../week_5.md) for the next one: [a rolling code](w5_rolling_code.md).
