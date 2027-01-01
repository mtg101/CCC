# Kuro's Keyestudio robot, from the box to demos
A beginner's guide to the robot Kuro bought to learn on (21 December 2026): the **Keyestudio Smart Robot Car (KS4036F)**. What's in the box, building it, what it can do, and the demos. Written from Keyestudio's own [online guide](https://docs.keyestudio.com/projects/KS4036/en/latest/index.html) before the robot arrived, and corrected as we try it: built 22 December 2026, [the remote control](#the-remote-control-drive-it-with-the-remotes-arrows) works in MakeCode, and `check_robot.py` passed (our Python driver is right), and so did the remote and both demos in Python, once the line sensors were set. Back to [micro:bit to Pico](../README.md). Python Hackers' Weeks 3 to 5 used it: they're [parked](../python_hackers/README.md) (1 January 2027), and the robot is a demo in Blocks to Python's Week 6 · What to do first: [day one](#day-one-when-it-arrives).

**Keyestudio's documentation: [https://docs.keyestudio.com/projects/KS4036/en/latest/](https://docs.keyestudio.com/projects/KS4036/en/latest/)**. Needed to build it (its [assembly pages](https://docs.keyestudio.com/projects/KS4036/en/latest/docs/3.Assemble%20the%20Robot%20Car.html), a picture for each step), and the place for the parts, Keyestudio's tutorials and downloads.

## Day one: when it arrives
Arrived and built 22 December 2026. The demos are [below](#the-demos).
- [ ] **Have ready:** 3 AAA batteries (plus spares); a club micro:bit and its USB lead; a second micro:bit with a battery pack (the radio remote); black PVC tape and lining paper (or any big white paper); a box to stand the robot on; a phone torch.
- [x] **Build it** (about 30 minutes): [Build it](#build-it-about-half-an-hour), below, with Keyestudio's [assembly pages](https://docs.keyestudio.com/projects/KS4036/en/latest/docs/3.Assemble%20the%20Robot%20Car.html) open for the pictures. The micro:bit's screen faces forward; battery wires in **VCC**.
- [x] **Check it** (10 minutes; passed 22 December 2026: every wheel, way and colour right first time; the line sensors needed setting, the next step): robot on the box, wheels in the air. Put [check_robot.py](check_robot.py) on it with `robot.py` ([how](#putting-a-demo-on-the-robot)) and press A through its steps: the left wheel forwards, the right wheel forwards, both backwards, each headlight red, green, blue, then the line sensors over tape and the distance to your hand. The wrong wheel, way or colour: tell Claude, and the driver gets fixed before going on.
- [x] **Set the line sensors** (10 minutes, 22 December 2026: as they came, even black looked white, and only the air looked black): see [setting the line sensors](#setting-the-line-sensors). Students did this themselves in Python Hackers' [Week 4](../python_hackers/week_4.md), now parked.
- [x] **Blocks to Python's Week 6 demos first** (both work as written, 22 December 2026: the line follower goes round the track sheet in the box at `SPEED = 35`, `TURN = 30`) (an hour or so), on the floor: [line_follower.py](line_follower.py) on a loop of tape (change `SPEED` and `TURN` until it keeps to the line), then [stop_before_hand.py](stop_before_hand.py) (change `STOP` and `NEAR` until it stops at your hand and backs off).
- [ ] **Tell Claude what you changed** (each number you tuned, and anything that didn't work), so the files in the repo match the robot.
- **Some other day:** Keyestudio's own [MakeCode tutorial](https://docs.keyestudio.com/projects/KS4036/en/latest/docs/4.MakecodeTutorial.html), and [the remote control](#the-remote-control-drive-it-with-the-remotes-arrows) in Python on the real robot (so far it's only been tried in the simulator).

## What you need
- **In the box:** the robot's base board (with the motors), an acrylic top plate, an ultrasonic sensor, 2 wheels, a ball wheel (it goes at the back), a holder for 3 AAA batteries, screws and nuts, **two screwdrivers**, a **Pozidriv** (Phillips) one for building it and a tiny **flat** one for the [line sensors' dials](#setting-the-line-sensors) (keep both with the robot), and an **infrared remote control**.
- **Not in the box:** a **micro:bit V2** (one of the club's) and **3 AAA batteries**.
- **To play with it:** the micro:bit's USB lead; **black tape and white paper** for a road (no map comes with it: black PVC electrical tape, about 20 mm wide, on lining paper is ideal); a **torch** (your phone's will do) for light following; a box to stand it on with its wheels in the air.

## Build it (about half an hour)
Keyestudio's [assembly page](https://docs.keyestudio.com/projects/KS4036/en/latest/docs/3.Assemble%20the%20Robot%20Car.html) has a picture for each step. No soldering.
1. **Peel the protective film** off the acrylic plate.
2. **Push the wheels** onto the motor shafts.
3. **The battery holder and top plate:** plug the battery holder's wires into the base's **VCC** socket first, then screw the plate on its pillars.
4. **The ball wheel** underneath.
5. **The ultrasonic sensor** (the two "eyes") at the front, then **slot the micro:bit in, its screen facing forward**, pushed fully home (its connector covers the edge of the micro:bit's round hole). **That slot is also its power:** the robot's batteries feed the micro:bit through the slot's **3V** and **GND** contacts when the robot's switched on, so it needs no battery pack or USB lead of its own (the USB lead is only for sending code).
6. **3 AAA batteries** in, the right way round.

## What it has
| Part | What it does | Notes |
|---|---|---|
| **2 motors** | Drive the two wheels: forward, back, any speed | Steer by giving the wheels different speeds. No encoders, so moves are by time (they drift as the batteries run down) |
| **2 line sensors** underneath | "Am I over a black line?" | Each has a tiny dial (RP1, RP2) to set it: [setting the line sensors](#setting-the-line-sensors) |
| **Ultrasonic sensor** | How far away the thing in front is | About 4 cm to 3 m, in a narrow beam straight ahead |
| **2 light sensors** | Which side is brighter? | For following a torch |
| **2 coloured headlights** | Any colour, each side on its own | Indicators, a lights show, showing what it's "thinking" |
| **Infrared receiver** + the remote | Drive it with the remote's buttons | MakeCode: the Mini Car extension brings an **IrRemote** drawer with it (**connect IR receiver at P16** first, then the **IR button** blocks). Python: not Keyestudio's, but our own `ir.py` does (with `ir.RECEIVER = pin16`) |
| **Building-block holes** | Fix LEGO-style parts on | A face, a flag, a bulldozer blade |
| **The micro:bit itself** | Screen, buttons, speaker, microphone, accelerometer, compass, radio, Bluetooth | All still work on the robot |

There are no servo ports and no socket for a camera, and the course doesn't need them: it's built around what this robot has (decided 21 December 2026, for [Python Hackers](../python_hackers/week_3.md): 7 for the club, one per pair plus a spare, on its [BOM](../python_hackers/BOM.md#7-the-robots), and no cameras. Parked on 1 January 2027: none were bought, and Kuro's own is the only one).

## Golden rules
- **Power switch OFF while you download.** Otherwise a program that drives sets off as soon as it lands, and the robot leaves the table with its USB lead still in.
- **Test on the floor,** or on the box, wheels in the air.
- **Something odd?** Low batteries make it slow, wobbly and bad at following lines: try another set.
- **Switch it off and unplug the USB lead** before you take the micro:bit out or put it in.
- **Avoid strong sunlight** for line and light following: the sensors use (invisible) light too.

## Your first 10 minutes (MakeCode)
1. In [MakeCode](https://makecode.microbit.org/), start a **New Project**.
2. **Add the robot's blocks:** click **Extensions** (in the blocks list, or the cog), paste `https://github.com/keyestudio2019/MiniCar` into the search box (the whole address: it isn't in MakeCode's own list, so searching for its name finds nothing) and press Enter, then click **Mini Car** (MakeCode says it's a "user-provided extension, not endorsed by Microsoft": that's normal for a maker's own blocks). A new group of robot blocks appears in the list. (Keyestudio's example programs come with it already added: you can also drag one of their `.hex` files onto MakeCode.)
3. **Make it do one thing:** in **on start**: headlights green, both motors forward at a gentle speed, **pause** 1 second, stop, headlights off.
4. **Download it** ([connecting.md](../../connecting.md) has the steps), with the robot's switch off.
5. Unplug the USB lead, put the robot on the floor, **switch on.** It drives for a second and stops. You've made a robot move.

## The remote control: drive it with the remote's arrows
Tried on Kuro's robot, 22 December 2026. First pull the plastic tab out of the remote's battery compartment. The remote talks to the **infrared receiver** in the robot's base, on **pin 16**: flashes of invisible light, a different pattern for each button. The arrows drive it, **OK** stops it, and a happy face shows as soon as it's switched on, so you know the program's running.

**In MakeCode (blocks):** add the **Mini Car** extension (step 2 of [your first 10 minutes](#your-first-10-minutes-makecode)): it brings a second one with it, **IrRemote**, with the remote's blocks. Then:
- **on start:** **connect IR receiver at**, changed from **P0** to **P16**; then **show icon** (in **Basic**), a happy face.
- **forever:** **set** `button` **to** the round **IR button** block (the one with no dropdown: the code of the button being pressed, or 0), then an **if** with an **else if** for each button. In the **motor** block, **A** is the left wheel and **B** the right:
  - `button` **=** **IR button ▲**: motor A **Forward** speed 100, motor B **Forward** speed 100;
  - **▼**: both **Backward**;
  - **◀** (spin left): A **Backward**, B **Forward**;
  - **▶** (spin right): A **Forward**, B **Backward**;
  - **OK**: both at speed **0** (stop). It keeps doing the last thing until you press another button.

The same in MakeCode's **Python** view (with the extension added). **M1** is motor **A**, the left wheel, and **M2** is **B**, the right:

```python
irRemote.connect_infrared(DigitalPin.P16)
basic.show_icon(IconNames.HAPPY)

def on_forever():
    button = irRemote.return_ir_button()
    if button == irRemote.ir_button(IrButton.UP):
        MiniCar.motor(Motorlist.M1, Direction1.FORWARD, 100)
        MiniCar.motor(Motorlist.M2, Direction1.FORWARD, 100)
    elif button == irRemote.ir_button(IrButton.DOWN):
        MiniCar.motor(Motorlist.M1, Direction1.BACKWARD, 100)
        MiniCar.motor(Motorlist.M2, Direction1.BACKWARD, 100)
    elif button == irRemote.ir_button(IrButton.LEFT):
        MiniCar.motor(Motorlist.M1, Direction1.BACKWARD, 100)
        MiniCar.motor(Motorlist.M2, Direction1.FORWARD, 100)
    elif button == irRemote.ir_button(IrButton.RIGHT):
        MiniCar.motor(Motorlist.M1, Direction1.FORWARD, 100)
        MiniCar.motor(Motorlist.M2, Direction1.BACKWARD, 100)
    elif button == irRemote.ir_button(IrButton.OK):
        MiniCar.motor(Motorlist.M1, Direction1.FORWARD, 0)
        MiniCar.motor(Motorlist.M2, Direction1.FORWARD, 0)
basic.forever(on_forever)
```

**In MicroPython** (python.microbit.org, with our drivers): click **Import** on the Home page and pick the [starter](../drivers/hackers.hex) (it has `ir` and `robot`), then type this. The `ir` driver listens on pin 8 (the breadboard's), so it's told to use pin 16. The numbers are the remote's buttons, the way `ir.py` numbers them: **not** the same as the IrRemote blocks' (`ir.py` reads each button's 8 bits in the order they arrive, the way Arduino does, and MakeCode reads them the other way round, so OK is 64 in blocks and 2 here). They match Keyestudio's own Arduino codes for this remote (FF629D for ▲), and OK and ▲ were checked on Kuro's robot (22 December 2026):

```python
from microbit import *
import ir
import robot

ir.RECEIVER = pin16   # the robot's receiver is on pin 16 (the breadboard's is on pin 8)
SPEED = 40            # -100 to 100
display.show(Image.HAPPY)

while True:
    code = ir.receive()
    if code:
        button = ir.button(code)
        if button == 98:      # the up arrow
            robot.drive(SPEED, SPEED)
        elif button == 168:   # down
            robot.drive(-SPEED, -SPEED)
        elif button == 34:    # left: spin on the spot
            robot.drive(-SPEED, SPEED)
        elif button == 194:   # right
            robot.drive(SPEED, -SPEED)
        elif button == 2:     # OK: stop
            robot.drive(0, 0)
```

Send either one with the micro:bit **out of the robot** ([how](#putting-a-demo-on-the-robot)), try it on the box first (wheels in the air: ▲ turns both wheels forwards, ◀ the left one back), then on the floor. Some other button? Put `display.scroll(button)` after `button = ir.button(code)` to see its number.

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
**Written in MicroPython** (21 December 2026), with our own driver for the robot, [robot.py](../drivers/robot.py) (written for Python Hackers). The two demos wait for **A** (or **OK** on the remote) to start, and **B** (or **OK** again) to stop, so switching on never sets them off, and a robot that's driven off can be stopped from across the room. On the real robot (22 December 2026): `check_robot.py` passed, and `stop_before_hand.py` works as written, started and stopped from the remote, stopping short of a box. `line_follower.py` goes round the track sheet in the box at its numbers as written, once its [line sensors were set](#setting-the-line-sensors).
- **[check_robot.py](check_robot.py): run this first.** With the wheels in the air, it checks each wheel turns the right way and each headlight shows the right colour, then shows the line sensors and the distance live (A for each step).
- **[line_follower.py](line_follower.py):** idea 5, following a black tape road; the headlights show which way it's turning, and it stops if it loses the line.
- **[stop_before_hand.py](stop_before_hand.py):** ideas 6 and 7, a robot pet: it creeps forward, stops and beeps hello at your hand, backs off if you come too close, and follows as you back away.

Blocks to Python's Week 6 shows the last two ([the guide's Week 6 card](../../1%20-%20Microbits%20-%20Blocks%20to%20Python/assistant_guide.md#the-whats-next-demo)). More demos (a radio remote, a lights show, a guard dog and others) were written on 21 December 2026 and taken out the same day: they're in the repo's history.

### Setting the line sensors
Each line sensor has a tiny dial on the sensor board, **RP1** and **RP2**, that sets how much bounced-back infrared counts as "white". As they come, they may see everything as white, even black. Turn them with the robot's tiny **flat** screwdriver (it comes in the box, with a Pozidriv one for building it: **keep both with the robot**).
1. Put [Week 4's Start here program](../python_hackers/week_4.md#start-here-a-road-and-what-the-robot-sees) on it: the screen shows a light on each side whose sensor sees black. (On ours, RP1 is the light near **B**, RP2 near **A**: turn one and see which light changes.)
2. Robot on the **black** of a track, that sensor fully on the black. Turn its dial slowly until the light **changes**: that's the switch point. Leave it just where the light is **on**.
3. Slide it onto **white**: the light goes out. If not, nudge the dial back towards the switch point, and try again.
4. The other dial the same way. **The two dials turn opposite ways**, and the last nudge is tiny (RP2 needed the smallest turn possible). Turning them can't break anything.

### Putting a demo on the robot
1. Open [python.microbit.org](https://python.microbit.org/), click **Import** on its **Home** page, and choose the demo's `.py` file (it becomes the program).
2. Click **Files** on the left, then **Add files…**, and choose **robot.py** and **ir.py** ([robot.py](../drivers/robot.py), [ir.py](../drivers/ir.py): the demos stop and start from the remote too): the editor adds them to the project as modules, next to the program (it says so).
3. Plug the micro:bit into the laptop **on its own, out of the robot** (so it never has two kinds of power at once), and **Send to micro:bit**. Then unplug it, and with the robot **switched off**, push it into the robot's slot, screen facing forward.
4. Robot on the floor, switch on. An arrow on the screen means it's waiting: **A** (or the remote's **OK**) to go, **B** (or **OK**) to stop.

**Good to know:** the ultrasonic sensor sees in a narrow beam, from about 4 cm. Soft things (a jumper, a cushion) can give no echo at all, and `distance()` gives `0`: the pet treats that as "nothing there".

## And in Python
**Our demos use our own driver,** [robot.py](../drivers/robot.py) (speeds -100 to 100, colours with 255 brightest), on python.microbit.org: see [the demos](#the-demos). Keyestudio's [Python tutorial](https://docs.keyestudio.com/projects/KS4036/en/latest/docs/5.MicroPythonTutorial.html) is **MicroPython**, the kind our courses end with, with a driver file, `keyes_MiniCar.py` (in their download), that you put on the micro:bit next to your program:

```
from microbit import *
from keyes_MiniCar import *
minicar = MiniCar()
```

Then `minicar.Motor_L(1, 100)` drives the left wheel forward (1 is forward, 0 back), and there are blocks-like commands for the lights and the distance. Keyestudio uses the **Mu** editor; we use python.microbit.org, where our courses end. Their Python doesn't do the infrared remote: ours does ([the remote control](#the-remote-control-drive-it-with-the-remotes-arrows), with `ir.py`).

## When it goes wrong
- **Doesn't move:** is the switch on? Batteries in the right way? Battery wires in the **VCC** socket? micro:bit pushed fully home, screen forwards?
- **Moves, but not your program:** did the download finish (the micro:bit's light stops flashing)? Is the **Mini Car** extension in the project?
- **Never sees the line, or loses it:** [set the line sensors](#setting-the-line-sensors) first; then slower; out of the sunlight; a thicker, matte line.
- **Distance jumps about:** it sees in a narrow beam straight ahead, and nothing closer than about 4 cm; soft things (cushions, jumpers) soak up the sound.
- **Remote does nothing:** pull the plastic tab out of its battery first; point it at the robot's receiver (it's in the base, on pin 16); in MakeCode, check **connect IR receiver at** says **P16** (it starts on P0); in Python, check `ir.RECEIVER = pin16` is after `import ir`.

## Sources
- Keyestudio's online guide to the KS4036F: [contents](https://docs.keyestudio.com/projects/KS4036/en/latest/index.html), [downloads](https://docs.keyestudio.com/projects/KS4036/en/latest/docs/2.Download%20Code.html), [assembly](https://docs.keyestudio.com/projects/KS4036/en/latest/docs/3.Assemble%20the%20Robot%20Car.html), [MakeCode](https://docs.keyestudio.com/projects/KS4036/en/latest/docs/4.MakecodeTutorial.html), [MicroPython](https://docs.keyestudio.com/projects/KS4036/en/latest/docs/5.MicroPythonTutorial.html)
- Keyestudio's [wiki page](https://wiki.keyestudio.com/KS4036F_Keyestudio_Micro:bit_Smart_Robot_Car_(without_microbit)) for it
- Its MakeCode extension: [keyestudio2019/MiniCar](https://github.com/keyestudio2019/MiniCar)
