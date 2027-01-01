# micro:bits: Python Hackers
## Week 3: Robots: Make It Move
Week 3 of 6. The micro:bit Python editor (where we write the code): https://python.microbit.org/

> **Parked (1 January 2027):** this was Week 3 of Python Hackers, which became [micro:bit to Pico](../README.md) without it. Kept as it was, in no course now: see [what's parked](README.md).

How every class works, and Python and breadboard tips: [the course page](../README.md#for-students-how-weeks-1-and-2-work).

**Asking for help?** Say what you're trying to do and what happens instead, like "it drives forward, but it doesn't stop at my hand", not just "it's broken".

Today your micro:bit gets wheels. A robot is just a micro:bit that can move: your micro:bit is its brain, and the robot is its body, with two motors, a distance sensor on the front, line sensors underneath and coloured headlights. Every robot, from a robot vacuum to a Mars rover, does the same three things over and over: **sense, think, act**.

![Three boxes in a loop: Sense (what's around me? a wall, 8 cm ahead), Think (what should I do? closer than 10 cm?), Act (do it: back off), then a dashed arrow back to Sense: sense again, many times a second, which is your while True loop.](../ideas/sense_think_act.png)

**Your pair has its own robot today:** an assistant tells you which number is yours. Your pair's **spare micro:bit** is your robot's brain: your other one stays in the breakout, as always.

**The robot rules:**
- **Robots on the floor,** never on a table: they drive off the edge.
- **Switch the robot off** before a micro:bit goes in or comes out.
- **One at the robot, one at the laptop:** swap jobs each step.
- **Pick it up by its body,** not its wheels, and keep fingers away from the wheels while they turn.

**Coming up, at the end:** this week's big project, a robot pet that comes up to your hand and stops, and backs off if you come too close. First, a warm up, to get you there.

### Start here: make it move

**You need:** a [robot](BOM.md#7-the-robots), your pair's spare micro:bit, and its USB cable. Each part links to where to buy one, to build it at home.

1. **Code:** open [the starter](../drivers/hackers.hex) (**Home**, **Import**, `hackers.hex`: [like last week](../week_2.md#start-here-say-hello)). It has a driver for the robot, `robot`. Then:

```python
from microbit import *
import robot

display.show(Image.ARROW_N)
while True:
    if button_a.was_pressed():
        robot.drive(50, 50)
        sleep(1000)
        robot.stop()
```

2. **Try it in the simulator first:** press **A** on the simulator, and **Show serial** says what the wheels would do: `Wheels: 50 50`, then `Wheels: 0 0`.
3. [Send it](#send-it-to-the-robot) to your spare micro:bit, on its cable (not in the breakout).
4. **Into the robot:** robot **off**. Push the micro:bit into the robot's slot, its screen facing forward. Robot on the floor, switch on, and press **A**. It drives forward for a second, then stops!
5. Switch off, and swap jobs: whoever was at the robot types next.

- `robot.drive(50, 50)` sets each wheel's speed, the **left** one first: from -100 (full backwards) to 100 (full forwards). `robot.stop()` is `drive(0, 0)`.
- **Did it go dead straight?** Probably not: no two motors are quite the same. Welcome to robots: the real world is messier than code.

![Your robot steers like a tank: drive(60, 60) goes straight on, drive(20, 70) curves left, and drive(-50, 50) spins left on the spot. The faster wheel goes round the outside.](../ideas/tank_steer.png)

### Today
Each one opens in a new tab. Go in order: each one builds on the last.

**Warm up:**
1. **[Moves, a square and a dance](tutorials/w3_moves.md):** turn your moves into functions, drive a square, and put on a dance with the headlights.
   - **Talk about:** your square wasn't square. Is that a bug in your code? What's different each time: the batteries, the floor, the wheels?

**This week's big project: a robot pet**

A pet that comes up to your hand, stops to say hello, and backs away if you come too close. It uses the robot's distance sensor, on its front: it measures with an echo, like a bat.

2. **[Stop before the wall](tutorials/w3_robot_pet.md):** creep forward until something's close, then stop. Sense, think, act, in a loop.
   - **Talk about:** hands, books and walls echo, but what about a jumper, or a fluffy cushion? Where else does a machine stop by itself before it hits something?
3. **[A robot pet](tutorials/w3_robot_pet.md#a-robot-pet):** it follows your hand, says hello, and gets scared if you come too close, with headlights to show how it feels.
   - **Talk about:** what if something soft is in front, like a jumper? Try it. Why does a robot vacuum have bumpers as well?

### More
- **[Change it, and challenges: more robots](tutorials/w3_challenges.md):** a robot vacuum, a guard dog, draw with a pen, a dance to music, and more.

### Send it to the robot
Try your code in the simulator first (on the right of the editor): it runs your program, and **Show serial** says what the wheels and headlights would do. Then plug the USB cable into your spare micro:bit, and click **Send to micro:bit**.
- **The first time** (and whenever you swap laptop or micro:bit), follow the steps and pick your micro:bit from the list (like [connecting in MakeCode](../../connecting.md)). It's slow the first time, because it puts MicroPython onto your micro:bit.
- **Then** unplug it, robot off, micro:bit in (screen forwards), robot on.
- **Send to micro:bit doesn't work?** Click **Save** instead, and drag the file it downloads onto the **MICROBIT** drive.
- **Nothing happens?** Is the robot switched on, and the micro:bit pushed fully in? Ask an assistant if the robot's batteries are low: low batteries make it slow and wobbly.

### Before you go
- Robot switched off, your micro:bit out of it, and both back where an assistant says. Unplug the USB cables, and put every part back in the kit box.
- **Show your family** at pickup: tell them what sense, think, act means, and how a robot steers with no steering wheel.
- **Carry on at home: take your code home as a QR code.** In the editor, click in your code and press **Ctrl+A**, then **Ctrl+C**. Open **[mtg101.github.io/CCC/code](https://mtg101.github.io/CCC/code)**, paste it in (**Ctrl+V**), click **Make the QR code**, and scan it with a phone (your family's, at pickup). Your code is inside the link: nothing is uploaded. At home it runs in the simulator, which says what the wheels would do. [Step by step](../../saving.md#the-microbit-python-editor-pythonmicrobitorg-take-your-code-home).

### For families
- **What we did:** Your child worked in a pair to make a robot move: a square, a dance, and a robot pet that follows a hand. Sense, think, act: how every robot works.
- **At home:** Open the link from the QR code your child made at pickup (send it from the phone to a computer): it shows the program, and how to put it into [python.microbit.org](https://python.microbit.org/), where it runs in the simulator, no micro:bit needed. In the simulator, our robot driver says what the wheels would do.
- **Want to buy the kit to try at home?**
  - **The robot:** the [Keyestudio Smart Robot Car (KS4036F)](https://www.amazon.co.uk/dp/B0BY43BB3F), about £28 (December 2026), plus 3 AAA batteries. It can be coded in MakeCode blocks too: [our robot guide](../robot/keyestudio_robot.md).
  - **A micro:bit** to plug into it: the **micro:bit V2 Go** kit (the micro:bit, a USB cable and a battery pack), about £18 plus postage, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack).

---

[← Week 2](../week_2.md) · [All the parked weeks](README.md) · [Week 4 →](week_4.md)
