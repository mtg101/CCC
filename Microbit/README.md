# micro:bit
> **Blocks to Python** is a first full version, being refined and its code tested before it runs. **Python Hackers** is still a first draft (in MicroPython since 19 December 2026): all its code runs in the simulator (tested), but its circuits and its drivers for the screen, infrared and card reader haven't been tried on real parts. Python Robotics is only a sketch. Where every course has got to: [PLAN.md](../PLAN.md).

The [BBC micro:bit](https://microbit.org/) is a tiny computer with an LED screen, buttons, sensors, a speaker and radio. Students program it in [MakeCode](https://makecode.microbit.org/), which shows the same code as Blocks or Python, so it's a great way to move from blocks to typing real code.

## Why BBC?
**BBC** is the **British Broadcasting Corporation**, the UK's public TV and radio broadcaster, which is paid for by the TV licence fee. The BBC led the micro:bit's design with about 30 partners (Microsoft made MakeCode), and in 2016 gave one free to every Year 7 student in the UK: so the UK's TV licence fee payers helped pay for it. It's now run by a UK charity, the [Micro:bit Educational Foundation](https://microbit.org/), which also makes python.microbit.org and the official projects our courses link to. The name is a nod to the **BBC Micro**, the BBC's 1981 home computer that a generation of British programmers learned on.

Three 6-week courses, one after the other:

1. **[micro:bits: Blocks to Python](1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md)**: the intro. Two weeks of Blocks (a tour of the sensors with quick games, then radio between pairs, a fruit piano, a light strip and a door alarm on crocodile clips), then four of Python: blocks are Python too, why programmers type, and real MicroPython that makes the micro:bit talk and sing, then a radio treasure hunt. Needs micro:bits, plus light strips and crocodile clips ([kit list](1%20-%20Microbits%20-%20Blocks%20to%20Python/KIT.md), about £98, bought December 2026, plus about £4 of fruit each run).
2. **[micro:bits: Python Hackers](2%20-%20Microbits%20-%20Python%20Hackers/README.md)**: real circuits on a breadboard (lights, buttons, a screen, an infrared remote hacker, sensors for motion and doors, a card reader), coded in Python, then three weeks learning how locks, radios and servers get hacked, and how to stop it: alarms and safe-cracking, radio spies and secret codes, and red team against blue team. Its kit is about £383 in pairs, with the test kit that becomes the assistants' demo kit. The club's own micro:bits cover it, one per student.
3. **[micro:bits: Python Robotics](3%20-%20Microbits%20-%20Python%20Robotics/README.md)**: a sketch, not a course yet. Robots that move, follow roads, see with an AI camera and do things. First pick: DFRobot Maqueen Plus V3 robots in teams of 3 (a laser sensor built in), with an AI camera per team, about £850, or about £210 for one robot the whole class takes turns with (drones an option).

After Blocks to Python, students can also go on to the club's Python course (algorithms and data structures, on Raspberry Pis: small, cheap computers made in the UK for learning to code, used with a screen, keyboard and mouse), run by another teacher.

Every course uses the same step-by-step guide to pairing a micro:bit and downloading code, with screenshots: [connecting.md](connecting.md). And one guide to keeping projects (no logins: Share links, scanned as a QR code or copied onto paper, so students carry on at home), for students and families: [saving.md](saving.md). And wiring for the [Techno:bit tracker](https://mtg101.github.io/Techno-bit/tracker/)'s extras (a louder speaker, a light strip and a tiny screen): [techno_bit_extras.md](techno_bit_extras.md).

The pictures in the handouts are made by scripts in [tools/](tools/), never by hand, so they're easy to change and redo:
- **Wiring diagrams** (and the same circuits step by step, a few wires at a time): [tools/draw_wiring.py](tools/draw_wiring.py), into each course's `diagrams/`.
- **Idea pictures** (how something works: an echo, a replay attack, Alice, Bob and Eve): [tools/draw_ideas.py](tools/draw_ideas.py), into each course's `ideas/`.
- **Editor screenshots and short GIFs** (the blocks, the dot popup, autocomplete, a red squiggle), and **what you'll make** (the finished program running in the simulator: a still, or a GIF if it moves), taken from the real MakeCode and python.microbit.org: [tools/screenshots/](tools/screenshots/make_screenshots.js), into each course's `images/` (and the Share box for [saving.md](saving.md) into `images/saving/`: that one publishes a little heart project on MakeCode each time, so it only runs when asked for by name). Rerun it when an editor changes how it looks.
- **Photos of the real kit** (which leg is longer, which way a part goes in) are taken by hand: the list is in each course's device tests (Python Hackers': [device_tests.md](2%20-%20Microbits%20-%20Python%20Hackers/device_tests.md#photos-to-take)).
- The pairing screenshots in [connecting.md](connecting.md) were taken by hand too: the browser's own pairing box can't be scripted.

Back to the [main README](../README.md).
