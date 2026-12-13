# micro:bits: Python Inventors
![Under construction](../under_construction.svg)

> **Work in progress.** Replanned as a first draft (12 December 2026), not yet tried in class: none of the code or circuits has been tested (see [PLAN.md](../../PLAN.md)).

A 6-week course after [micro:bits: Blocks to Python](../1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md): real circuits on a breadboard, coded in **Python**. LEDs and a button, a knob and a colour-mixing LED, a distance sensor, a screen, then an alarm with a light strip, ending with a gadget each pair invents.

## The six weeks
| Week | Handout (web page) | Quick win | Main build | New Python ideas |
|---|---|---|---|---|
| 1 | [**Traffic Lights in Python**](https://mtg101.github.io/CCC/mb-inv-1) ([Markdown](week_1.md)) | Blink an LED in Python | Traffic lights with a function, then a crossing button | Pins in Python, `def` with inputs, `if`; debugging: circuit or code? |
| 2 | [**Knobs and Colours**](https://mtg101.github.io/CCC/mb-inv-2) ([Markdown](week_2.md)) | The knob on a bar graph | A colour knob on the RGB LED | Numbers and maths, `1023 - knob`, random colours; graphing a sensor |
| 3 | [**How Far, on Average?**](https://mtg101.github.io/CCC/mb-inv-3) ([Markdown](week_3.md)) | Show the distance | A parking sensor, then smoothing out jumpy readings | `if`/`elif`/`else`, `for` loops, averages, `return`; testing against a ruler |
| 4 | [**A Screen Full of Words**](https://mtg101.github.io/CCC/mb-inv-4) ([Markdown](week_4.md)) | "Hello!" on the screen | A dashboard: the knob, temperature and light, with labels | Strings, joining text and numbers |
| 5 | [**Alarm!**](https://mtg101.github.io/CCC/mb-inv-5) ([Markdown](week_5.md)) | A light strip that sees you coming | A tripwire alarm with a secret code | Modes (a variable that remembers what state it's in), `global`, a shared function; a test table |
| 6 | [**Invent a Gadget**](https://mtg101.github.io/CCC/mb-inv-6) ([Markdown](week_6.md)) | (none: plan first) | Each pair's own gadget, from the parts so far | Planning a program, one function per part, test as you build |

Each title opens the handout as a web page, as students see it in class (add `/tv` for the classroom TV, like [mb-inv-1/tv](https://mtg101.github.io/CCC/mb-inv-1/tv)). Edit the Markdown: the web pages are built from it (see [SHORT_LINKS.md](../../SHORT_LINKS.md)).

## Links
- **Helper's guide** (how each class runs, helping with circuits and Python, before the course, week by week): [helper_guide.md](helper_guide.md)
- Student page (share this one): [students.md](students.md)
- Kit list: [KIT.md](KIT.md) · Shopping list (draft): [BOM.md](BOM.md)
- Wiring diagrams: [diagrams/](diagrams/), drawn by [../tools/draw_wiring.py](../tools/draw_wiring.py) (change a circuit in the script, then run `python Microbit/tools/draw_wiring.py` from the top folder)
- More screen ideas, for Week 4 and the gadgets: [oled_sessions_notes.md](oled_sessions_notes.md), screen lessons first written for an earlier plan of the Python course, then dropped there.
- Planning status and to-dos: [PLAN.md](../../PLAN.md)

## Who it's for
For students who've done [micro:bits: Blocks to Python](../1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md): they've typed MakeCode Python and MicroPython, worked in pairs, and clipped a fruit piano and a light strip onto the pins. Now they build real circuits on a breadboard: distance sensors, knobs and screens, things the micro:bit doesn't already have. (The club's other Python course, run by another teacher, is algorithms and data structures on a laptop: a different way on.)

**In pairs**, one kit box per pair. **The kit** ([BOM.md](BOM.md)) is bought before the course starts. Coded in **MakeCode Python** all six weeks (see the [helper's guide](helper_guide.md#which-python)).

## After this course
- **[micro:bits: Python Robotics](../3%20-%20Microbits%20-%20Python%20Robotics/README.md)** (still an idea): robots that drive, follow lines and see walls, with the same distance sensor as their eyes, in Python.
- **[Raspberry Pi Pico Electronics](../../Other%20Courses/IDEAS.md#raspberry-pi-pico-electronics)** (an idea): a different small computer, programmed in MicroPython, like the end of Blocks to Python.
