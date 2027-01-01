# Week 6 · micro:bits: Blocks to Python
## The robot: how it works
The robot in the corner follows a road by itself, and stops before it bumps into your hand. Its brain is a **micro:bit**, the same as yours, and its programs are Python you can read: a loop, some `if`s, and a few new names. This page shows you what's going on inside. Back to [Week 6](../week_6.md).

![Three boxes in a loop: Sense (what's around me? a wall, 8 cm ahead), Think (what should I do? closer than 10 cm?), Act (do it: back off), then a dashed arrow back to Sense: sense again, many times a second, which is your while True loop.](../../2%20-%20Microbits%20-%20Microbit%20to%20Pico/ideas/sense_think_act.png)

**Every robot does three things, over and over: sense, think, act.** Look, decide, move. Then look again. That's a `while True:` loop with an `if` inside, which is exactly what your treasure detector is: it senses the radio signal, decides how strong it is, and shows it.

### What's on it
- **A micro:bit** in the slot at the front. Take it out and the robot does nothing at all.
- **Two wheels**, each with its own motor. It steers like a tank: both wheels the same speed goes straight on, and one slower than the other turns.
- **Two line sensors** underneath: little eyes that point at the floor, and only know one thing each: black, or not black.
- **A distance sensor**: the two round "eyes" at the front.
- **Two headlights** that can be any colour.

The micro:bit doesn't know how to talk to any of these. So the robot's programs start with `import robot`: a **driver**, code somebody's already written that does know. You've done the same with the light strip (`import neopixel`).

### Demo 1: follow the road
The road is black tape on white paper.

![Following a line: when both sensors see black, it goes straight on; when only the left one does, it turns left; when only the right one does, it turns right.](../../2%20-%20Microbits%20-%20Microbit%20to%20Pico/ideas/line_follow.png)

Each line sensor shines a light at the floor and looks at what bounces back. White paper bounces a lot back. Black tape soaks it up. So each one answers a single question: **am I over the black?**

Here's the heart of the program. **Read it before you read on:** what will the robot do when only its left sensor is over the black?

```python
from microbit import *
import robot

SPEED = 35
TURN = 30

while True:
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

- `robot.on_line()` is **sense**. It gives back two answers at once, one for each sensor: `True` over the black, `False` over the white.
- The `if`, `elif`, `elif`, `else` is **think**: four things it might see, and what to do about each.
- `robot.drive(left wheel, right wheel)` is **act**. Speeds go from -100 (full speed backwards) to 100 (full speed forwards). So `robot.drive(-TURN, SPEED)` turns the left wheel backwards and the right one forwards: it swings left, back towards the line.
- **It never sees the road ahead.** It can't. It only knows what's under it right now, and it checks a hundred times a second. That's enough.

Watch it on a bend: it wiggles. Each wiggle is one trip round the loop that found the line had moved.

### Demo 2: stop before your hand
Hold your hand out in front of it. It creeps towards you, stops short, and backs away if you come closer.

![The distance sensor clicks out a ping of ultrasound towards your hand, and times how long the echo takes to come back. Twice as long means twice as far.](../../2%20-%20Microbits%20-%20Microbit%20to%20Pico/ideas/echo.png)

The distance sensor works like a bat. One "eye" sends out a click of sound, too high for you to hear. The other listens for the echo. The longer the echo takes, the further away the thing is. Parking sensors on cars work the same way.

**Read it first:** what does it do when your hand is 15 cm away? And 5 cm?

```python
from microbit import *
import robot

NEAR = 10
STOP = 20
SPEED = 35

while True:
    cm = robot.distance()
    if cm > 0 and cm < NEAR:
        robot.drive(-SPEED, -SPEED)
        display.show(Image.SURPRISED)
    elif cm > 0 and cm < STOP:
        robot.stop()
        display.show(Image.HAPPY)
    else:
        robot.drive(SPEED, SPEED)
        display.show(Image.ASLEEP)
    sleep(60)
```

- `robot.distance()` is **sense**: how far away the thing in front is, in centimetres.
- **Why `cm > 0`?** When no echo comes back (nothing there, or something soft that swallows the sound, like a jumper), the driver gives back **0**. Without that check, "nothing there" would look like "touching my nose", and it would run away from thin air.
- The three parts of the `if` are three zones: too close (back off), just right (stop), far away (come closer).
- It's the same shape as the line follower. Only the sense and the act are different.

**The real demos have a few more lines**, so that button **A** starts them and **B** stops them, and they change the headlights' colour. The whole programs: [line_follower.py](../../2%20-%20Microbits%20-%20Microbit%20to%20Pico/robot/line_follower.py) and [stop_before_hand.py](../../2%20-%20Microbits%20-%20Microbit%20to%20Pico/robot/stop_before_hand.py).

### Try it
Ask an assistant first: there's only one robot, so you'll take turns. **Keep its power switch off while you send a program**, and hold it or put it on the floor before you switch it on: it can drive off a table.

1. **Predict, then change one number.** In the line follower, what happens if `SPEED` is 70? (Try it: does it still stay on the road?) In the other one, what if `STOP` is 40?
2. **Get the programs:** open [python.microbit.org](https://python.microbit.org/), click **Home**, then **Import**, and pick the starter, `hackers.hex` (download it [here](https://mtg101.github.io/CCC/code/hackers.hex) first). It has the `robot` driver in it. Type one of the programs above in place of its code.
3. **Send it** with the micro:bit **out of the robot**, plugged into the laptop on its own ([how to send](../week_5.md#send-it-to-your-microbit)). Then, with the robot switched **off**, push the micro:bit into its slot, lights facing forward.
4. **No robot free?** The programs run in the editor's simulator too. There's no robot there, so the driver prints what the wheels would do: click **Show serial** under the simulator.

### Change it
- **Headlights:** `robot.lights((0, 255, 0), (255, 0, 0))` makes the left one green and the right one red. Each colour is three numbers, red, green and blue, from 0 to 255. Make it show green when it's on the line and red when it's lost.
- **A square:** forwards for a second, turn for a bit, four times. A `for` loop. How long is "a bit"? Only trying will tell you.
- **Lost the road?** Now it stops. Make it spin slowly on the spot until it finds the black again.
- **Follow me:** change the second program so it keeps exactly 15 cm from your hand, forwards or backwards.
- **Your treasure detector, on wheels:** a robot that drives faster as the beacon's signal gets stronger. What would it need to sense? What would it do?

**Going further:** everything the robot can do, and how to build and set one up, is in [the robot guide](../../2%20-%20Microbits%20-%20Microbit%20to%20Pico/robot/keyestudio_robot.md). Want one at home? See [Keep going at home](../README.md#keep-going-at-home).

---

Done? Go back to the tab with [Week 6's page](../week_6.md) for the next one.
