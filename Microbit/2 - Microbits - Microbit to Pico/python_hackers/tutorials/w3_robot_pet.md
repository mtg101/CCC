# Week 3 · micro:bits: Python Hackers
## Stop before the wall, then a robot pet
On the robot, with your pair's spare micro:bit. The Python editor: https://python.microbit.org/

![Three boxes in a loop: Sense (what's around me? a wall, 8 cm ahead), Think (what should I do? closer than 10 cm?), Act (do it: back off), then a dashed arrow back to Sense: sense again, many times a second, which is your while True loop.](../../ideas/sense_think_act.png)

The robot's two round "eyes" at the front are a **distance sensor**. It works like a bat: one eye sends out a "ping!" of sound too high for you to hear (**ultrasound**), the other listens for the echo, and the time it takes says how far away things are. Parking sensors on cars and automatic doors do the same. `robot.distance()` gives the distance in cm, or **0** if no echo came back (too far, or something soft and fluffy).

![The distance sensor clicks out a ping of ultrasound towards your hand, and times how long the echo takes to come back. Twice as long means twice as far.](../../ideas/echo.png)

### Stop before the wall
A new program (from [the starter](../../drivers/hackers.hex)):

```python
from microbit import *
import robot

STOP = 20
going = False

while True:
    if button_a.was_pressed():
        going = True
    if button_b.was_pressed():
        going = False
        robot.stop()
    if going:
        cm = robot.distance()
        if cm > 0 and cm < STOP:
            robot.stop()
            display.show(Image.HAPPY)
        else:
            robot.drive(35, 35)
            display.show(Image.ARROW_N)
    sleep(50)
```

[Send it](../week_3.md#send-it-to-the-robot), and put the robot on the floor facing a wall, a box or a chair, a metre away. Press **A**: it creeps forward, and stops 20 cm away. Press **B** to stop it any time.

- **Sense, think, act:** every time round the loop, it **senses** (`robot.distance()`), **thinks** (the `if`) and **acts** (the wheels). Twenty times a second.
- `going` remembers whether **A** has started it. That's a **mode**: the loop does something different in each.
- `cm > 0` is there because 0 means "no echo": nothing in front (or something soft). Without it, the robot would stop when there's nothing there!
- **Slow is your friend:** at 35 it has time to see the wall. Try 80: does it still stop in time?

**What does it actually see?** Stand the robot on a box, wheels in the air, with the cable in, and add `print(cm)` under `cm = robot.distance()`. **Show serial** shows every reading as you move your hand. That's how robot engineers debug: look at what the sensor really says.

### A robot pet
Now make it a pet. Three distances, three moods: far away, it comes to you (sleepy blue); just right, it stops and is happy (green); too close, it backs off (scared red). Change the program to this:

```python
from microbit import *
import robot

NEAR = 10
STOP = 20
SPEED = 35
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
going = False

while True:
    if button_a.was_pressed():
        going = True
    if button_b.was_pressed():
        going = False
        robot.stop()
        robot.lights_off()
    if going:
        cm = robot.distance()
        if cm > 0 and cm < NEAR:
            robot.drive(-SPEED, -SPEED)
            robot.lights(RED, RED)
            display.show(Image.SURPRISED)
        elif cm > 0 and cm < STOP:
            robot.stop()
            robot.lights(GREEN, GREEN)
            display.show(Image.HAPPY)
        else:
            robot.drive(SPEED, SPEED)
            robot.lights(BLUE, BLUE)
            display.show(Image.ASLEEP)
    sleep(50)
```

Press **A**, and hold your hand out in front of it. It comes up to your hand and stops. Move your hand closer: it backs away. Pull your hand back slowly: it follows!

- `elif` means "else, if": the `if`s are checked in order, and only the first one that's true happens. So **too close** has to come first: if `STOP` were checked first, 5 cm would count as "just right".
- **Tune it:** change `NEAR` and `STOP` until it feels like a pet. Write down what you tried.
- **Make it yours:** a happy beep when it reaches you (`import music`, then `music.pitch(880, 100, pin=None, wait=False)`: `pin=None` keeps the sound off pin 0, the robot's light sensor), a different face, a different colour for each mood.

---

Done? Go back to the tab with [Week 3's page](../week_3.md).
