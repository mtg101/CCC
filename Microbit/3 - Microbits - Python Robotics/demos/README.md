# Robot demos: Kuro's Keyestudio robot
Demo programs for [Kuro's robot](../keyestudio_robot.md), the Keyestudio Smart Robot Car (KS4036F), in **MicroPython on [python.microbit.org](https://python.microbit.org/)**, the editor Blocks to Python and Python Hackers end with. For showing anyone what a robot course could be: Blocks to Python's Week 6 robot demo (the first two), assistants, the Club Manager and families. Back to [the Python Robotics README](../README.md).

**Written before the robot arrived (21 December 2026):** they run on a stand-in micro:bit on a laptop, and the driver sends the robot exactly the commands Keyestudio's own code does, but nobody's tried them on the real robot yet. Expect to tune the speeds and distances (the numbers in capitals at the top of each).

| File | What it does |
|---|---|
| [robot.py](../../2%20-%20Microbits%20-%20Python%20Hackers/drivers/robot.py) | **The driver**, needed by every demo but the remote: `drive`, `stop`, `lights`, `on_line`, `distance`, `light` (how to use them is at its top). Our own, GPL, written from Keyestudio's guide. It lives with Python Hackers' drivers (its robot weeks use it), and is in their [starter project](../../2%20-%20Microbits%20-%20Python%20Hackers/drivers/hackers.hex) |
| [check_robot.py](check_robot.py) | **Run this first:** with the wheels in the air, checks each wheel turns the right way and each headlight shows the right colour, then shows the line sensors and distance live (A for each step) |
| [line_follower.py](line_follower.py) | Follows a black tape road; the headlights show which way it's turning, and it stops if it loses the line |
| [stop_before_hand.py](stop_before_hand.py) | A robot pet: creeps forward, stops and beeps hello at your hand, backs off if you come too close, follows as you back away |
| [radio_robot.py](radio_robot.py) and [remote.py](remote.py) | Drive it by tilting a second micro:bit (remote.py on that one, with a battery pack). The robot stops by itself if it loses the remote |
| [lights_show.py](lights_show.py) | A dance: moves, headlight colours and notes together |
| [tape_program.py](tape_program.py) | A program written on the floor: it drives over groups of tape strips and does what each group says (1: beep, 2: spin, 3: dance, 4: the end). How to lay the tape is at the top of the file |
| [guard_dog.py](guard_dog.py) | Sits on guard; anything closer than 30 cm gets flashing red and blue lights, a siren, a "who's there?" face and a lunge. B shows how many intruders it caught |
| [robot_vacuum.py](robot_vacuum.py) | Wanders a tape-bordered "room", turning away from furniture and backing off the border, so it never escapes. B shows how many bumps |

## More demo ideas (planned 21 December 2026, not written yet)
All with the robot straight out of the box (the tape program, guard dog and robot vacuum, planned here too, are written: above). Ranked by wow for the effort; each says what it shows off, and which course it points to.

| Demo | What it does | Shows off | Points to |
|---|---|---|---|
| **Moth and cockroach** | Moth: chases a torch (phone torch) round the floor. Press B: cockroach, it runs from the light and hides in the dark | The two light sensors, steering towards the brighter side | Robotics' sense, think, act |
| **Police car** | Red and blue headlights flashing, a siren, chasing your hand; stops and "arrests" it (a jingle) | Ultrasonic following plus lights and sound | Just fun: families at pickup |
| **Clap commander** | Clap once: forward. Twice: turn. Three times: spin. It listens only when stopped (the motors are noisy) | The micro:bit's microphone, counting claps | Robotics' hearing idea |
| **Don't pick me up** | Lift it and it panics: wheels spin, red lights, a squeal; put it down and it calms down | The accelerometer | A robot that knows how it's held |
| **Treasure hunter** (a stretch) | Finds Blocks to Python's Week 6 radio beacon by itself: spins, listens for where the beeps are strongest, drives that way, repeats | Radio signal strength, a search strategy | Blocks to Python's treasure hunt, done by a robot |
| **Lap timer** | Follows a loop of tape with a finish strip across it, and shows each lap's time; tune the speed to beat it | Timing, line following | Robotics Week 1's calibrating, test tables |
| **TV remote driving** | Drive it with the infrared remote in the box, or any TV remote | Infrared codes | Python Hackers Week 3 (needs `ir.py` on pin 16: to try) |

**To check on the real robot first:** that the music doesn't upset the right light sensor (both use pin 0: it matters only if the moth makes sounds while it steers), that the motors don't fool the microphone (clap commander), and that the compass works so close to the motors (not used above, for that reason).

## Putting a demo on the robot
1. Open [python.microbit.org](https://python.microbit.org/), then **Open...** and choose the demo's `.py` file (it becomes the program).
2. **Open...** again and choose **robot.py** ([download it](../../2%20-%20Microbits%20-%20Python%20Hackers/drivers/robot.py) from Python Hackers' drivers): the editor adds it to the project as a module, next to the program (it says so). Not needed for remote.py.
3. **Switch the robot off** (or it drives off with the USB lead in), plug the micro:bit in, and **Send to micro:bit**.
4. Unplug the USB lead, robot on the floor, switch on. An arrow on the screen means it's waiting: **A** to go, **B** to stop.

For the radio remote, send remote.py to a second micro:bit (with a battery pack), and radio_robot.py to the robot's. Both use radio group 42: change both if another robot's near.

## Good to know
- **Every demo waits for A**, so switching on never sets it off.
- The music plays on the micro:bit's speaker, and also on pin 0, which the robot uses for its right light sensor. Harmless, as no demo uses the light sensors.
- The ultrasonic sensor sees in a narrow beam, from about 4 cm. Soft things (a jumper, a cushion) can give no echo at all, and `distance()` gives `0`: the pet treats that as "nothing there".
- **Keyestudio's own Python** uses their driver, `keyes_MiniCar.py`, in the Mu editor (see [the guide](../keyestudio_robot.md#and-in-python)). Ours does the same things with friendlier numbers: speeds -100 to 100, colours 255 for brightest.
- **The infrared remote** isn't in these demos: Keyestudio's Python can't read it, but Python Hackers' [ir.py](../../2%20-%20Microbits%20-%20Python%20Hackers/drivers/ir.py) reads the same kind of remote, with its receiver pin changed to 16 (the robot's). One to try.
