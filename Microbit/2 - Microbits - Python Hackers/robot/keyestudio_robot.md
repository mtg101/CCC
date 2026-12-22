# Kuro's Keyestudio robot, from the box to demos
A beginner's guide to the robot Kuro bought to learn on (21 December 2026): the **Keyestudio Smart Robot Car (KS4036F)**. What's in the box, building it, what it can do, and the demos. Written from Keyestudio's own [online guide](https://docs.keyestudio.com/projects/KS4036/en/latest/index.html), before the robot arrived: correct it once we've tried it. Back to [Python Hackers](../README.md), whose Weeks 3 to 5 use it · What to do first: [day one](#day-one-when-it-arrives).

## Day one: when it arrives
Due 22 December 2026. The demos are [below](#the-demos).
- [ ] **Have ready:** 3 AAA batteries (plus spares); a club micro:bit and its USB lead; a second micro:bit with a battery pack (the radio remote); black PVC tape and lining paper (or any big white paper); a box to stand the robot on; a phone torch.
- [ ] **Build it** (about 30 minutes): [Build it](#build-it-about-half-an-hour), below. The micro:bit's screen faces forward; battery wires in **VCC**.
- [ ] **Check it** (10 minutes): robot on the box, wheels in the air, **switch off while sending**. Put [check_robot.py](check_robot.py) on it with `robot.py` ([how](#putting-a-demo-on-the-robot)) and press A through its steps: the left wheel forwards, the right wheel forwards, both backwards, each headlight red, green, blue, then the line sensors over tape and the distance to your hand. The wrong wheel, way or colour: tell Claude, and the driver gets fixed before going on.
- [ ] **Blocks to Python's Week 6 demos first** (an hour or so), on the floor: [line_follower.py](line_follower.py) on a loop of tape (change `SPEED` and `TURN` until it keeps to the line), then [stop_before_hand.py](stop_before_hand.py) (change `STOP` and `NEAR` until it stops at your hand and backs off).
- [ ] **Tell Claude what you changed** (each number you tuned, and anything that didn't work), so the files in the repo match the robot.
- **Some other day:** Keyestudio's own [MakeCode tutorial](https://docs.keyestudio.com/projects/KS4036/en/latest/docs/4.MakecodeTutorial.html), the infrared remote in Python (Python Hackers' `ir.py` on pin 16).

## What you need
- **In the box:** the robot's base board (with the motors), an acrylic top plate, an ultrasonic sensor, 2 wheels, a ball wheel (it goes at the back), a holder for 3 AAA batteries, screws and nuts, **two screwdrivers**, and an **infrared remote control**.
- **Not in the box:** a **micro:bit V2** (one of the club's) and **3 AAA batteries**.
- **To play with it:** the micro:bit's USB lead; **black tape and white paper** for a road (no map comes with it: 19 mm black PVC tape on lining paper is ideal); a **torch** (your phone's will do) for light following; a box to stand it on with its wheels in the air.

## Build it (about half an hour)
Keyestudio's [assembly page](https://docs.keyestudio.com/projects/KS4036/en/latest/docs/3.Assemble%20the%20Robot%20Car.html) has a picture for each step. No soldering.
1. **Peel the protective film** off the acrylic plate.
2. **Push the wheels** onto the motor shafts.
3. **The battery holder and top plate:** plug the battery holder's wires into the base's **VCC** socket first, then screw the plate on its pillars.
4. **The ball wheel** underneath.
5. **The ultrasonic sensor** (the two "eyes") at the front, then **slot the micro:bit in, its screen facing forward**, pushed fully home (its connector covers the edge of the micro:bit's round hole).
6. **3 AAA batteries** in, the right way round.

## What it has
| Part | What it does | Notes |
|---|---|---|
| **2 motors** | Drive the two wheels: forward, back, any speed | Steer by giving the wheels different speeds. No encoders, so moves are by time (they drift as the batteries run down) |
| **2 line sensors** underneath | "Am I over a black line?" | Each has a little adjusting screw if it doesn't see the line |
| **Ultrasonic sensor** | How far away the thing in front is | About 4 cm to 3 m, in a narrow beam straight ahead |
| **2 light sensors** | Which side is brighter? | For following a torch |
| **2 coloured headlights** | Any colour, each side on its own | Indicators, a lights show, showing what it's "thinking" |
| **Infrared receiver** + the remote | Drive it with the remote's buttons | MakeCode only: Keyestudio's Python doesn't do the remote |
| **Building-block holes** | Fix LEGO-style parts on | A face, a flag, a bulldozer blade |
| **The micro:bit itself** | Screen, buttons, speaker, microphone, accelerometer, compass, radio, Bluetooth | All still work on the robot |

There are no servo ports and no socket for a camera, and the course doesn't need them: it's built around what this robot has (decided 21 December 2026: the club buys 3 for [Python Hackers](../week_3.md), no cameras).

## Golden rules
- **Power switch OFF while you download.** Otherwise a program that drives sets off as soon as it lands, and the robot leaves the table with its USB lead still in.
- **Test on the floor,** or on the box, wheels in the air.
- **Something odd?** Low batteries make it slow, wobbly and bad at following lines: try another set.
- **Switch it off and unplug the USB lead** before you take the micro:bit out or put it in.
- **Avoid strong sunlight** for line and light following: the sensors use (invisible) light too.

## Your first 10 minutes (MakeCode)
1. In [MakeCode](https://makecode.microbit.org/), start a **New Project**.
2. **Add the robot's blocks:** click **Extensions** (in the blocks list, or the cog), paste `https://github.com/keyestudio2019/MiniCar` into the search box and press Enter, then click it. A new group of robot blocks appears in the list. (Keyestudio's example programs come with it already added: you can also drag one of their `.hex` files onto MakeCode.)
3. **Make it do one thing:** in **on start**: headlights green, both motors forward at a gentle speed, **pause** 1 second, stop, headlights off.
4. **Download it** ([connecting.md](../../connecting.md) has the steps), with the robot's switch off.
5. Unplug the USB lead, put the robot on the floor, **switch on.** It drives for a second and stops. You've made a robot move.

## What you can do with it (easy first)
Each one is a project in Keyestudio's [MakeCode tutorial](https://docs.keyestudio.com/projects/KS4036/en/latest/docs/4.MakecodeTutorial.html) (the numbers are theirs), or an idea of ours.
1. **Lights** (3.6.1): headlights in any colour; flash them like indicators.
2. **Drive** (3.6.2): forward, back, spin. Then **a square:** forward, turn, four times. It won't be square at first: change the turn's time until it is (that's calibrating).
3. **A dance** (ours): moves, lights and a tune from the micro:bit's speaker, all together.
4. **Follow a torch** (3.6.3 and 3.6.4): show the light sensors' numbers on the screen, then turn towards the brighter side.
5. **Follow a line** (3.6.5 and 3.6.6): tape a loop of black tape on paper. First show what the two sensors see, then: both on the line, go straight; only the left, turn left; only the right, turn right. Too wobbly? Go slower.
6. **Don't crash** (3.6.7 and 3.6.8): show the distance, then stop (or turn away) when something's closer than 15 cm.
7. **Follow your hand** (3.6.9): keep 15 cm from your hand: closer, back off; further, catch up. A robot pet.
8. **The remote** (3.7.0 and 3.7.1): each remote button drives it a different way.
9. **Radio remote** (ours): a second micro:bit sends "forward", "left" and so on as you tilt it; the robot's micro:bit obeys. Give them both a radio group nobody else uses.
10. **A phone app over Bluetooth** (3.7.2 and 3.7.3): Keyestudio's app drives it. Fun, but in MakeCode a program can't use Bluetooth and radio together.
11. **Use the micro:bit's own senses** (ours): clap to start (microphone), stop if it's picked up (accelerometer), drive north (compass), a beep and a face on the screen when it sees something.

## The demos
**Written in MicroPython** (21 December 2026), with our own driver for the robot, [robot.py](../drivers/robot.py) (Python Hackers' driver). Each waits for **A** to start and **B** to stop, so switching on never sets it off. Not tried on the real robot yet: expect to tune the speeds and distances (the numbers in capitals at the top of each).
- **[check_robot.py](check_robot.py): run this first.** With the wheels in the air, it checks each wheel turns the right way and each headlight shows the right colour, then shows the line sensors and the distance live (A for each step).
- **[line_follower.py](line_follower.py):** idea 5, following a black tape road; the headlights show which way it's turning, and it stops if it loses the line.
- **[stop_before_hand.py](stop_before_hand.py):** ideas 6 and 7, a robot pet: it creeps forward, stops and beeps hello at your hand, backs off if you come too close, and follows as you back away.

Blocks to Python's Week 6 shows the last two ([the guide's Week 6 card](../../1%20-%20Microbits%20-%20Blocks%20to%20Python/assistant_guide.md#the-whats-next-demo)). More demos (a radio remote, a lights show, a guard dog and others) were written on 21 December 2026 and taken out the same day: they're in the repo's history.

### Putting a demo on the robot
1. Open [python.microbit.org](https://python.microbit.org/), click **Import** on its **Home** page, and choose the demo's `.py` file (it becomes the program).
2. Click **Files** on the left, then **Add files…**, and choose **robot.py** ([download it](../drivers/robot.py)): the editor adds it to the project as a module, next to the program (it says so).
3. **Switch the robot off** (or it drives off with the USB lead in), plug the micro:bit in, and **Send to micro:bit**.
4. Unplug the USB lead, robot on the floor, switch on. An arrow on the screen means it's waiting: **A** to go, **B** to stop.

**Good to know:** the ultrasonic sensor sees in a narrow beam, from about 4 cm. Soft things (a jumper, a cushion) can give no echo at all, and `distance()` gives `0`: the pet treats that as "nothing there".

## And in Python
**Our demos use our own driver,** [robot.py](../drivers/robot.py) (with Python Hackers' drivers) (speeds -100 to 100, colours with 255 brightest), on python.microbit.org: see [the demos](#the-demos). Keyestudio's [Python tutorial](https://docs.keyestudio.com/projects/KS4036/en/latest/docs/5.MicroPythonTutorial.html) is **MicroPython**, the kind our courses end with, with a driver file, `keyes_MiniCar.py` (in their download), that you put on the micro:bit next to your program:

```
from microbit import *
from keyes_MiniCar import *
minicar = MiniCar()
```

Then `robot.Motor_L(1, 100)` drives the left wheel forward (1 is forward, 0 back), and there are blocks-like commands for the lights and the distance. Keyestudio uses the **Mu** editor; we use python.microbit.org, where our courses end. Their Python doesn't do the infrared remote (Python Hackers' `ir.py` might: one to try).

## When it goes wrong
- **Doesn't move:** is the switch on? Batteries in the right way? Battery wires in the **VCC** socket? micro:bit pushed fully home, screen forwards?
- **Moves, but not your program:** did the download finish (the micro:bit's light stops flashing)? Is the Mini Robot extension in the project?
- **Loses the line:** slower; out of the sunlight; a thicker, matte line; then the sensors' adjusting screws.
- **Distance jumps about:** it sees in a narrow beam straight ahead, and nothing closer than about 4 cm; soft things (cushions, jumpers) soak up the sound.
- **Remote does nothing:** point it at the robot's receiver; check the program has the remote blocks (and it's MakeCode, not Python).

## Sources
- Keyestudio's online guide to the KS4036F: [contents](https://docs.keyestudio.com/projects/KS4036/en/latest/index.html), [downloads](https://docs.keyestudio.com/projects/KS4036/en/latest/docs/2.Download%20Code.html), [assembly](https://docs.keyestudio.com/projects/KS4036/en/latest/docs/3.Assemble%20the%20Robot%20Car.html), [MakeCode](https://docs.keyestudio.com/projects/KS4036/en/latest/docs/4.MakecodeTutorial.html), [MicroPython](https://docs.keyestudio.com/projects/KS4036/en/latest/docs/5.MicroPythonTutorial.html)
- Keyestudio's [wiki page](https://wiki.keyestudio.com/KS4036F_Keyestudio_Micro:bit_Smart_Robot_Car_(without_microbit)) for it
- Its MakeCode extension: [keyestudio2019/MiniCar](https://github.com/keyestudio2019/MiniCar)
