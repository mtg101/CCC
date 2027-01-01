# Week 4 · micro:bits: Python Hackers
## A self-driving car
On the robot, on your road map. The Python editor: https://python.microbit.org/

![Three boxes in a loop: Sense (what's around me? a wall, 8 cm ahead), Think (what should I do? closer than 10 cm?), Act (do it: back off), then a dashed arrow back to Sense: sense again, many times a second.](../../ideas/sense_think_act.png)

A real self-driving car does two jobs at once: it keeps to its lane, and it watches for things in the road. Yours can too: last week's distance sensor and this week's line following, in one loop. Sense **both**, think, act.

### Follow the road, and stop for things in it
A new program, putting together what you've made (from [the starter](../../drivers/hackers.hex)):

```python
from microbit import *
import robot

SPEED = 35
TURN = 30
STOP = 15
AMBER = (255, 120, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)
OFF = (0, 0, 0)
going = False
last = "left"

def follow():
    global last
    left, right = robot.on_line()
    if left and right:
        robot.drive(SPEED, SPEED)
        robot.lights(WHITE, WHITE)
    elif left:
        robot.drive(-TURN, SPEED)
        robot.lights(AMBER, OFF)
        last = "left"
    elif right:
        robot.drive(SPEED, -TURN)
        robot.lights(OFF, AMBER)
        last = "right"
    elif last == "left":
        robot.drive(-TURN, SPEED)
    else:
        robot.drive(SPEED, -TURN)

while True:
    if button_a.was_pressed():
        going = True
    if button_b.was_pressed():
        going = False
        robot.stop()
        robot.lights_off()
    if going:
        cm = robot.distance()
        if cm > 0 and cm < STOP:
            robot.stop()
            robot.lights(RED, RED)
            display.show(Image.NO)
        else:
            display.show(Image.ARROW_N)
            follow()
    sleep(10)
```

Put your tuned `SPEED` and `TURN` from [Follow the road](w4_follow_the_road.md) at the top. [Send it](../week_3.md#send-it-to-the-robot), press **A**, and while it drives, put a box (or a paper cup "person") in the road in front of it. It stops, brake lights red. Take the box away: it drives on.

- **Following the road is now a function,** `follow()`, so the loop reads like the car's rules: if something's in the road, stop; otherwise, follow the road.
- `global last` lets `follow()` change `last`, which lives outside it, up at the top.
- **The headlights indicate:** amber on the side it's turning, white going straight, red when it brakes.
- **It's checking the distance every time round:** that takes a moment (it waits for the echo), so the loop's a little slower than before. Does it still follow the road as well? If not, slow it down.

### Test it like a car maker
Car makers test every situation, over and over. Copy this onto paper, add your own rows, and tick each one:

| Do this | It should | Did it? |
|---|---|---|
| A box in the road on a straight | Stop, red lights, go again when it's gone | |
| A box in the road on a bend | Stop | |
| A box beside the road, not in it | Keep going | |
| A cushion or a jumper in the road | ? | |
| Your hand, coming at it fast | ? | |

The cushion's the interesting one: soft things soak up the ping, so there's no echo, and `distance()` says 0, as if nothing's there. **Every sensor can be fooled.** That's why real self-driving cars use several different kinds, so one can catch what another misses.

---

Done? Go back to the tab with [Week 4's page](../week_4.md).
