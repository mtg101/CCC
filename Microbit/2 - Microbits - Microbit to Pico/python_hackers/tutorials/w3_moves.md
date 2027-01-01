# Week 3 · micro:bits: Python Hackers
## Moves, a square and a dance
On the robot, with your pair's spare micro:bit. The Python editor: https://python.microbit.org/

![Your robot steers like a tank: drive(60, 60) goes straight on, drive(20, 70) curves left, and drive(-50, 50) spins left on the spot. The faster wheel goes round the outside.](../../ideas/tank_steer.png)

`robot.drive(left, right)` is all the robot knows: two wheel speeds. Real robot programmers build their own moves out of it, as **functions**, so the rest of the program reads like instructions: forward, turn right, back.

### Moves as functions
Start a new program (from [the starter](../../drivers/hackers.hex), so the robot's driver is in it):

```python
from microbit import *
import robot

SPEED = 50

def forward(ms):
    robot.drive(SPEED, SPEED)
    sleep(ms)
    robot.stop()

def back(ms):
    robot.drive(-SPEED, -SPEED)
    sleep(ms)
    robot.stop()

def left(ms):
    robot.drive(-SPEED, SPEED)
    sleep(ms)
    robot.stop()

def right(ms):
    robot.drive(SPEED, -SPEED)
    sleep(ms)
    robot.stop()

display.show(Image.ARROW_N)
while True:
    if button_a.was_pressed():
        forward(1000)
        right(500)
        back(1000)
        left(500)
```

[Send it](../week_3.md#send-it-to-the-robot), put it in the robot on the floor, and press **A**: forward, spin right, back, spin left.

- Each move takes **how long**, in milliseconds (thousandths of a second): `forward(1000)` is one second. Your robot has no way to measure how far it's gone, so time is all it has.
- `SPEED` is in capitals because it's a setting you choose once, at the top. Change it there, and every move changes.
- Turning on the spot: one wheel forwards, the other backwards.

### Drive a square
A square is four times: a side, then a quarter turn. Add a setting for how long a quarter turn takes, under `SPEED`:

```python
TURN = 450
```

Then change what **A** does:

```python
    if button_a.was_pressed():
        for side in range(4):
            forward(1000)
            right(TURN)
```

Put a bit of tape on the floor where it starts. Does it come back to the tape?

**Calibrating:** it probably turns too far, or not far enough. Change `TURN` (bigger turns further) until a quarter turn is a quarter turn. Write down each number you try, and what happened: that's a test table. Engineers calibrate every real robot like this.

- **Talk about:** try the same `TURN` on another part of the floor, or with the robot's batteries low. Does it still work? A robot that measures with time is always a bit wrong. Real ones count how far their wheels have turned, or look where they are.

### A dance, with the headlights
The robot's two headlights take any colour: `(red, green, blue)`, each 0 to 255. Add these above the loop:

```python
GREEN = (0, 255, 0)
PINK = (255, 0, 120)

def dance():
    for i in range(4):
        robot.lights(GREEN, PINK)
        left(300)
        robot.lights(PINK, GREEN)
        right(300)
    robot.lights_off()
```

And make **B** dance, inside the loop:

```python
    if button_b.was_pressed():
        dance()
```

Make it your own: more moves, more colours, a shake (tiny lefts and rights), a reverse with red lights.

---

Done? Go back to the tab with [Week 3's page](../week_3.md) for the big project: [stop before the wall](w3_robot_pet.md).
