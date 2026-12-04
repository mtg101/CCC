# Microbit Blocks to Python
![Under construction](../under_construction.svg)

> **Work in progress.** A first draft, not yet refined or tried in class, and the code samples haven't been tested yet (see [PLAN.md](../../PLAN.md)).

A 6-week follow-on course that builds on the MakeCode Blocks students already know. MakeCode can flip any project between Blocks and Python, so students start by looking at their own block programs as Python, then gradually start typing it themselves. For students who've done [Microbit and MakeCode Blocks](../1%20-%20Microbit%20and%20Makecode%20Blocks/README.md) (or lots of Scratch).

Quick top link: https://github.com/mtg101/CCC

Student start page: [handout.md](handout.md)

Planning status and to-dos (code samples still to test): [PLAN.md](../../PLAN.md)

## The big idea
MakeCode lets you flip the same program between **Blocks**, **Python** and **JavaScript**. Nothing changes except how it looks. That's the whole trick of this course:

1. Build something in blocks you already understand
2. Flip it to Python and spot which bits of text are which blocks
3. Change something in the Python, flip back, and see the blocks changed too
4. Gradually write more and more in Python first, using blocks only when you're stuck
5. Finish by writing "real" MicroPython in the official micro:bit Python editor, with no blocks to fall back on

And JavaScript? We show it once or twice to make the point that **it's all just code**. Blocks, Python and JavaScript are different ways of writing the same instructions. Once you get one, the others are much less scary.

## Why this suits us
From [the Scratch 2026-11 learnings](../../Scratch%202026-11/learnings.md): our Duke of Edinburgh helpers are the Scratch experts, and the rest of us are "just" experienced developers. Well, this course is where the old timers get to shine. Indentation errors, typos, reading an error message: that's our day job!

## How every session works
Same shape every week, as suggested in learnings.md. No big speeches, no handout per class.

**Arriving (people trickle in, that's fine)**
- "Come in, grab a laptop and a micro:bit, open [the start page](handout.md). Today we're making X." That's the whole intro. About 30 seconds.
- Each session's first goal works in the simulator, so nobody waits for a micro:bit or a USB cable to see something happen.

**1. Fast feedback: Goal**
- A small thing everybody can get working in 10-15 minutes, built in blocks first and then flipped to Python (later in the course: Python first).
- Test it in the simulator, then download it to a real micro:bit.

**2. Understand it: Change It**
- Every session has a few "change it" questions. The answer is always: find the line of Python, change it, test it.
- This is the bit that matters most. We want students to realise *they* are in charge of what the code does, not just following instructions.
- Helpers: walk round asking "what would you change?" and "which line do you think does that?"

**3. Get creative: Stretch**
- Ideas for students who finish early, or for at home. Mixed ability is normal, so stretch goals should keep the fast ones busy without the slower ones feeling behind.

**Showing off (last 5 minutes, when families arrive)**
- Anyone who wants to can show what they made. Real micro:bits are great for this because you can hand them to your family.

## The six sessions
Full plans, helper notes and common bugs are in [sessions.md](sessions.md).

| Week | Title | Big idea | Python bits |
|---|---|---|---|
| 1 | Same Code, Three Languages | Blocks, Python and JavaScript are the same program | Flipping views, reading code |
| 2 | Typing Is Coding | Write Python yourself, and learn to fix your own bugs | Events, `def`, indentation, error messages |
| 3 | Keeping Score | Variables and decisions with the micro:bit's sensors | Variables, `if` / `elif` / `else`, `global` |
| 4 | Loops Save Typing | Loops and lists make text quicker than blocks | `for`, `range`, lists |
| 5 | Talking Micro:bits | Radio messages, written in Python first | Radio, sending numbers and strings, functions |
| 6 | Real Python | No blocks to fall back on: the micro:bit Python editor | `from microbit import *`, `while True`, `import random` |

## What you need
- Laptops with Chrome or Edge (so WebUSB downloads work, no drag-and-drop needed)
- micro:bits and USB cables, ideally one per student, or at least one per pair
- Battery packs if you want micro:bits to go home with families for the showcase
- Week 4 stretch (traffic lights) uses the breadboard kit from the intro course: LEDs, resistors, jumper wires, edge connector. It's only a stretch: every main session needs just laptops, micro:bits and cables

## Saving work (no accounts needed)
- MakeCode saves projects in the browser on that laptop. That's fine if the laptops aren't wiped, but don't rely on it.
- Each week is its own small project, so nobody *needs* last week's work.
- If a student wants to keep going at home: click **Share** to get a link, or **Download** the `.hex` file and email it to their family. Both open again in MakeCode at home, no account required.
- The micro:bit Python editor (week 6) works the same way: **Save** downloads a `.py` or `.hex` file.

## Two kinds of "Python", and why that's OK
MakeCode's Python is a slightly special version that maps exactly onto blocks (`basic.show_string("Hi")`). The official micro:bit Python editor uses MicroPython, which is closer to the Python you'd use on a laptop (`display.scroll("Hi")`).

The shape is the same (indentation, `if`, `for`, variables, functions); just the names of things differ. We hold back MicroPython until week 6 so it's a "level up" moment, and so students learn the most useful lesson of all: **different libraries name things differently, and you can look them up.**

## Links
- MakeCode for micro:bit: https://makecode.microbit.org/
- micro:bit Python editor (MicroPython): https://python.microbit.org/
- MakeCode Python reference: https://makecode.microbit.org/reference
- MicroPython micro:bit docs: https://microbit-micropython.readthedocs.io/
- Cheat sheet for students: [cheatsheet.md](cheatsheet.md)
