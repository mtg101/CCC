# Robot demos: Kuro's Keyestudio car
Demo programs for [Kuro's robot](../keyestudio_car.md), the Keyestudio Smart Robot Car (KS4036F), in **MicroPython on [python.microbit.org](https://python.microbit.org/)**, the editor Blocks to Python and Python Hackers end with. For showing anyone what a robot course could be: Blocks to Python's Week 6 robot demo (the first two), assistants, the Club Manager and families. Back to [the Python Robotics README](../README.md).

**Written before the robot arrived (21 December 2026):** they run on a stand-in micro:bit on a laptop, and the driver sends the car exactly the commands Keyestudio's own code does, but nobody's tried them on the real car yet. Expect to tune the speeds and distances (the numbers in capitals at the top of each).

| File | What it does |
|---|---|
| [minicar.py](minicar.py) | **The driver**, needed by every demo but the remote: `drive`, `stop`, `lights`, `on_line`, `distance`, `light` (how to use them is at its top). Our own, GPL, written from Keyestudio's guide |
| [line_follower.py](line_follower.py) | Follows a black tape road; the headlights show which way it's turning, and it stops if it loses the line |
| [stop_before_hand.py](stop_before_hand.py) | A robot pet: creeps forward, stops and beeps hello at your hand, backs off if you come too close, follows as you back away |
| [radio_car.py](radio_car.py) and [remote.py](remote.py) | Drive it by tilting a second micro:bit (remote.py on that one, with a battery pack). The car stops by itself if it loses the remote |
| [lights_show.py](lights_show.py) | A dance: moves, headlight colours and notes together |

## Putting a demo on the car
1. Open [python.microbit.org](https://python.microbit.org/), then **Open...** and choose the demo's `.py` file (it becomes the program).
2. **Open...** again and choose **minicar.py**: the editor adds it to the project as a module, next to the program (it says so). Not needed for remote.py.
3. **Switch the car off** (or it drives off with the USB lead in), plug the micro:bit in, and **Send to micro:bit**.
4. Unplug the USB lead, car on the floor, switch on. An arrow on the screen means it's waiting: **A** to go, **B** to stop.

For the radio remote, send remote.py to a second micro:bit (with a battery pack), and radio_car.py to the car's. Both use radio group 42: change both if another robot's near.

## Good to know
- **Every demo waits for A**, so switching on never sets it off.
- The music plays on the micro:bit's speaker, and also on pin 0, which the car uses for its right light sensor. Harmless, as no demo uses the light sensors.
- The ultrasonic sensor sees in a narrow beam, from about 4 cm. Soft things (a jumper, a cushion) can give no echo at all, and `distance()` gives `None`: the pet treats that as "nothing there".
- **Keyestudio's own Python** uses their driver, `keyes_MiniCar.py`, in the Mu editor (see [the guide](../keyestudio_car.md#and-in-python)). Ours does the same things with friendlier numbers: speeds -100 to 100, colours 255 for brightest.
- **The infrared remote** isn't in these demos: Keyestudio's Python can't read it, but Python Hackers' [ir.py](../../2%20-%20Microbits%20-%20Python%20Hackers/drivers/ir.py) reads the same kind of remote, with its receiver pin changed to 16 (the car's). One to try.
