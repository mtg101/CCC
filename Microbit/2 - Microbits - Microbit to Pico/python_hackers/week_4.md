# micro:bits: Python Hackers
## Week 4: Robots: Follow the Road
Week 4 of 6. The micro:bit Python editor (where we write the code): https://python.microbit.org/

> **Parked (1 January 2027):** this was Week 4 of Python Hackers, which became [micro:bit to Pico](../README.md) without it. Kept as it was, in no course now: see [what's parked](README.md).

How every class works, and Python and breadboard tips: [the course page](../README.md#for-students-how-weeks-1-and-2-work).

**Asking for help?** Say what you're trying to do and what happens instead, like "it follows the straight bit, but drives off at the bend", not just "it's broken".

Warehouse robots follow lines on the floor, and self-driving cars keep to their lane. Your robot has two **line sensors** underneath, at the front: each shines invisible infrared light at the floor and sees how much bounces back. White paper bounces lots back; black tape hardly any. Today your pair makes a road map of a little town, and your robot learns to drive it by itself.

**The same robot as last week,** and the same robot rules: on the floor, switched off to swap micro:bits, one at the robot and one at the laptop, fingers away from the wheels.

**Coming up, at the end:** this week's big project, a self-driving car that follows your road, stops when something's in the way, and indicates at the bends. First, a road, and a warm up, to get you there.

### Start here: a road, and what the robot sees

**You need:** a [robot](BOM.md#7-the-robots), your pair's spare micro:bit and its USB cable, a piece of [lining paper](BOM.md#8-the-maps) about a metre long, [black tape](BOM.md#8-the-maps), felt tips, and your robot's tiny flat screwdriver. Each part links to where to buy one, to build it at home.

1. **The road and its town:** tape your paper to the floor at the corners with masking tape. One of you makes a loop of black tape on it: an oval, or a rounded shape with gentle bends (no sharp corners yet), pressed down flat. The other draws a town round it with the felt tips: houses, a school, a park, a zebra crossing. Give your town a name. **No black felt tip near the road:** the robot would think it's road too.
2. **Code:** open [the starter](../drivers/hackers.hex), then:

```python
from microbit import *
import robot

while True:
    left, right = robot.on_line()
    display.clear()
    if left:
        display.set_pixel(0, 2, 9)
    if right:
        display.set_pixel(4, 2, 9)
    sleep(50)
```

3. [Send it](week_3.md#send-it-to-the-robot), put the micro:bit in the robot, and switch on. **Don't let it drive:** this program doesn't move the wheels. Hold the robot over the road and slide it slowly across the tape. A light on the left of the screen means the left sensor sees black; on the right, the right one.

4. **Tune its eyes.** Each line sensor has a tiny dial on top, **RP1** and **RP2**: it decides how much bounced-back light counts as white. Probably neither light comes on over black yet. Put the robot down with one sensor on the black, and turn its dial with the flat screwdriver, slowly, until that side's light **just** comes on. Slide it onto white: the light should go out. If it doesn't, turn back a tiny bit and try again. Then the other dial.
   - **Which dial is which?** Turn one and see which light changes. They turn opposite ways, and the last turn is tiny. You can't break it.
   - This is **calibrating**, like finding `TURN` in Week 3: every robot's eyes are a bit different, so you set them on your own road.

- `robot.on_line()` gives back **two** answers at once, left and right, each True (black) or False. `left, right = ...` puts one in each.
- **Try a marker line too:** draw a thick line with a black marker. Does the robot see it? Some black inks are invisible to infrared!

### Today
Each one opens in a new tab. Go in order: each one builds on the last.

**Warm up:**
1. **[Follow the road](tutorials/w4_follow_the_road.md):** three `if`s, and the robot drives your road by itself.
   - **Talk about:** going slowly works better. Why? (Think about how often it checks the sensors.)

![Following a line: when both sensors see black, it goes straight on; when only the left one does, it turns left; when only the right one does, it turns right.](../ideas/line_follow.png)

**This week's big project: a self-driving car**

Your robot drives your road by itself, stops when something's in the way and goes again when it's gone, and indicates at the bends.

2. **[A self-driving car](tutorials/w4_self_driving.md):** line following and the distance sensor, together in one loop.
   - **Talk about:** a self-driving car hits something. Whose fault is it: the programmer's, the company's, the person in the seat? What would you want it to do if it can't stop in time?

### More
- **[Change it, and challenges: more roads](tutorials/w4_challenges.md):** a race against the clock, a convoy of two robots, a room it can't escape, a program written in tape, and more.

### Before you go
- Robot switched off, your micro:bit out of it, and both back where an assistant says. Peel the tape off the paper and roll the paper up (or leave your map where an assistant says, for next time).
- **Show your family** at pickup: tell them how a robot follows a line with just two eyes that only know black and white.
- **Carry on at home: take your code home as a QR code.** In the editor, click in your code and press **Ctrl+A**, then **Ctrl+C**. Open **[mtg101.github.io/CCC/code](https://mtg101.github.io/CCC/code)**, paste it in (**Ctrl+V**), click **Make the QR code**, and scan it with a phone (your family's, at pickup). Your code is inside the link: nothing is uploaded. At home, the page tells you to start from [the starter](../drivers/hackers.hex), for the drivers. [Step by step](../../saving.md#the-microbit-python-editor-pythonmicrobitorg-take-your-code-home).

### For families
- **What we did:** Your child coded a robot to follow a road made of black tape, then a self-driving car that stops for things in its way, tested with a test table, the way real engineers check their work.
- **At home:** Open the link from the QR code your child made at pickup (send it from the phone to a computer): it shows the program, and how to put it into [python.microbit.org](https://python.microbit.org/), where it runs in the simulator, no micro:bit needed.
- **Want to buy the kit to try at home?**
  - **The robot:** the [Keyestudio Smart Robot Car (KS4036F)](https://www.amazon.co.uk/dp/B0BY43BB3F), about £28 (December 2026), plus 3 AAA batteries. It can be coded in MakeCode blocks too: [our robot guide](../robot/keyestudio_robot.md).
  - **A micro:bit** to plug into it: the **micro:bit V2 Go** kit (the micro:bit, a USB cable and a battery pack), about £18 plus postage, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack).

---

[← Week 3](week_3.md) · [All the parked weeks](README.md) · [Week 5 →](week_5.md)
