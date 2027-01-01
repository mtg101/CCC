# Parked: the rest of Python Hackers
Back to [micro:bits: micro:bit to Pico](../README.md).

> **Parked (1 January 2027): in no course, and not kept up to date.** Python Hackers was the club's second micro:bit course, drafted in December 2026 and never run. Its best parts that need no breadboard went into [Blocks to Python](../../1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md) (the alarm, the ciphers, the robot as a demo), its Weeks 1 and 2 became the start of [micro:bit to Pico](../README.md), and what was left wasn't enough for a course: robots for a whole class cost too much. This folder is what was left.

It's kept because the pages are finished drafts whose code still works (the [code tests](../../../TESTS.md#microbit-code-tests) still run every program here in python.microbit.org's simulator), and parts of it may come back: as a Pico version of a week, as a stretch in Blocks to Python's More, or as a demo. None of its circuits was tried on real parts, except on Kuro's own robot.

## What's here
Four weeks, each a handout with its own step-by-step pages in [tutorials/](tutorials/). They say "Week 3" to "Week 6" because that's what they were in Python Hackers: they aren't micro:bit to Pico's weeks.

| Was | Handout | What it was |
|---|---|---|
| Week 3 | [Robots: Make It Move](week_3.md) | Code a robot in Python: drive, turn, a square and a dance, then a robot pet that stops before walls and comes to your hand |
| Week 4 | [Robots: Follow the Road](week_4.md) | Follow a road on the floor, then a self-driving car that stops for things in its way |
| Week 5 | [Remote Control Hacking](week_5.md) | Read a light strip remote's infrared codes, copy its buttons, hijack a robot by radio, and stop the hijackers with a rolling code |
| Week 6 | [Alarms, Scams and Secret Codes](week_6.md) | Crack a safe, build a burglar alarm and fool its sensors, send secret messages and crack them, and spot the phish |

And the course's own pages, as they stood, all six weeks of it:
- [assistant_guide.md](assistant_guide.md): the guide for the teacher and assistants, with the robot rules and "Security, safely".
- [KIT.md](KIT.md) and [BOM.md](BOM.md): the kit and the shopping list, in four options, from about £277 with no robots to about £560. **Nothing on it is to be bought.**
- [device_tests.md](device_tests.md): what was still to try on real parts.
- [IDEAS.md](IDEAS.md): ideas for extras.
- [staying_safe.md](staying_safe.md): scams, a family password and where to get help, for students and families.

## Still used from outside this folder
These stayed where they were, in micro:bit to Pico's folder, because other pages use them:
- **The drivers and the starter** ([../drivers/](../drivers/): `oled.py`, `robot.py`, `ir.py` and `hackers.hex`): micro:bit to Pico's Week 2 uses the screen's, and Blocks to Python's tiny screen page uses the starter.
- **Kuro's robot** ([../robot/](../robot/keyestudio_robot.md)): his guide and the demo programs Blocks to Python shows in its Week 6.
- **The pictures** ([../diagrams/](../diagrams/), [../ideas/](../ideas/), [../images/](../images/)): the drawing scripts still make them there.

## What Kuro already has from it
The test kit he bought on 28 December 2026 ([what he bought](../PURCHASES.md)) has parts only these weeks use: 2 motion sensors, 2 infrared receivers, a pack of 25 infrared LEDs, and a USB light strip with its remote. Blocks to Python's breadboard stretches use the motion sensor and a receiver; the rest are spare.
