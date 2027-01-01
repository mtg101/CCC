# Week 4 · micro:bits: Python Hackers
## Follow the road
On the robot, on your road map. The Python editor: https://python.microbit.org/

![Following a line: when both sensors see black, it goes straight on; when only the left one does, it turns left; when only the right one does, it turns right.](../../ideas/line_follow.png)

The robot doesn't see the road: it only has two little eyes underneath that each say "black" or "not black". That's enough. Check them many times a second, steer back towards the black each time, and the robot follows the road.

### Three ifs
A new program (from [the starter](../../drivers/hackers.hex)):

```python
from microbit import *
import robot

SPEED = 35
TURN = 30
going = False

while True:
    if button_a.was_pressed():
        going = True
    if button_b.was_pressed():
        going = False
        robot.stop()
    if going:
        left, right = robot.on_line()
        if left and right:
            robot.drive(SPEED, SPEED)
        elif left:
            robot.drive(-TURN, SPEED)
        elif right:
            robot.drive(SPEED, -TURN)
        else:
            robot.stop()
    sleep(10)
```

[Send it](../week_3.md#send-it-to-the-robot), put the robot on the road with both sensors over the tape, and press **A**. It wobbles its way round!

- **Both see black:** it's on the road, so straight on. **Only the left one:** the road's bending left, so turn left (left wheel back a little, right wheel forward). **Only the right one:** turn right.
- **Neither:** it's lost the road, so it stops. (Press **B**, put it back, press **A**.)
- The loop goes round about 100 times a second (`sleep(10)`). That's what makes the wobbles small.

### Tune it
Make a test table on paper: a row for each try, with `SPEED`, `TURN`, and what happened (one lap? left the road at the big bend?).
- **Leaves the road at a bend?** Slower `SPEED`, or a bigger `TURN`.
- **Wobbles a lot on the straight?** A smaller `TURN`.
- **What's the fastest `SPEED` that still does a whole lap?** Faster means less time to notice the bend.

### Don't get lost
At a sharp bend, both sensors can come off the road on the outside, and it stops. But it knows which way it was turning when it lost the road: keep turning that way, and it finds it again. Add `last = "left"` under `going = False`, and change the four ifs to this:

```python
        if left and right:
            robot.drive(SPEED, SPEED)
        elif left:
            robot.drive(-TURN, SPEED)
            last = "left"
        elif right:
            robot.drive(SPEED, -TURN)
            last = "right"
        elif last == "left":
            robot.drive(-TURN, SPEED)
        else:
            robot.drive(SPEED, -TURN)
```

- `last` **remembers** the side the road was on. When it's lost, the robot keeps turning that way until a sensor sees black again.
- Try a tighter bend now. Does it still lose the road? (Take it off the paper: it'll spin, looking for a road that isn't there. Press **B**.)

---

Done? Go back to the tab with [Week 4's page](../week_4.md) for the big project: [a self-driving car](w4_self_driving.md).
