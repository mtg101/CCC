# Microbit Blocks to Python
![Under construction](../under_construction.svg)

> **Work in progress.** A first draft, not yet refined or tried in class, and the code samples haven't been tested yet (see [PLAN.md](../../PLAN.md)).

A 6-week follow-on course that builds on the MakeCode Blocks students already know. MakeCode can flip any project between Blocks and Python, so students start by looking at their own block programs as Python, then gradually start typing it themselves. For students who've done [Microbit and MakeCode Blocks](../1%20-%20Microbit%20and%20Makecode%20Blocks/README.md) (or lots of Scratch).

It comes in **two tracks**, the same Python either way: a **kit track**, with an OLED screen on a breadboard from Week 1 (and LEDs in Week 4), and a **micro:bit only** track that needs nothing but micro:bits. Each has its own session plans: [with the breadboard kit](sessions_kit.md) or [micro:bit only](sessions_microbit_only.md).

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

**Show your family (last 5 minutes)**
- No show and tell to the class: it leaves students who are behind feeling bad. Instead, encourage students to show their family what they made at pickup. Real micro:bits are great for this because you can hand them over.

**Arriving late or missing a week**
- Each week is its own small project, so a missed week doesn't matter, and a latecomer starts on the same first goal as everyone else.
- Week 5 is in pairs: a latecomer pairs with another latecomer, joins a pair as a three (same group number), or uses a helper's micro:bit as their partner.

**Helping**
- The [Assistant's guide](../../Intro%20Scratch%20Course/assistant_guide.md) for the Intro Scratch Course works here too: let them drive, ask what they're trying to do, and watch for the quiet ones.

## The six sessions
Full plans, helper notes and common bugs: [sessions_kit.md](sessions_kit.md) (with the breadboard kit) or [sessions_microbit_only.md](sessions_microbit_only.md).

| Week | Title | Big idea | Python bits | Kit track: the OLED screen |
|---|---|---|---|---|
| 1 | Same Code, Three Languages | Blocks, Python and JavaScript are the same program | Flipping views, reading code | Wire it up; the dice shows "You rolled" and the number |
| 2 | Typing Is Coding | Write Python yourself, and learn to fix your own bugs | Events, `def`, indentation, error messages | A name badge where the whole name fits |
| 3 | Keeping Score | Variables and decisions with the micro:bit's sensors | Variables, `if` / `elif` / `else`, `global` | Steps and temperature as labelled numbers |
| 4 | Loops Save Typing | Loops and lists make text quicker than blocks | `for`, `range`, lists | Loops draw circles and grids, a list becomes a bar chart; traffic light LEDs |
| 5 | Talking Micro:bits | Radio messages, written in Python first | Radio, sending numbers and strings, functions | A chat screen, kept tidy by a function |
| 6 | Real Python | No blocks to fall back on: the micro:bit Python editor | `from microbit import *`, `while True`, `import random` | The screen from MicroPython, with Kitronik's driver files |

The micro:bit only track does the same on the 5×5 screen.

## What you need
- Laptops with Chrome or Edge (so WebUSB downloads work, no drag-and-drop needed)
- micro:bits and USB cables, ideally one per student, or at least one per pair
- Battery packs if you want micro:bits to go home with families for the showcase
- **Kit track:** the breadboard kit from the intro course (Kitronik 5609 breakout and breadboard, jumper wires, and LEDs and resistors for Week 4), plus an **OLED screen** per kit, with pins 19 and 20 fitted onto each breakout without soldering (hammer headers, or another way: see the BOM). Costed in the intro course's [BOM](../1%20-%20Microbit%20and%20Makecode%20Blocks/BOM.md#oled-screens-for-the-blocks-to-python-kit-track). Leave each screen wired up in its kit's box between weeks
- **micro:bit only track:** nothing else. It's also the fallback for anyone whose kit won't work that day
- **Anything on a breadboard has a wiring diagram** (drawn by the intro course's [tools/draw_wiring.py](../1%20-%20Microbit%20and%20Makecode%20Blocks/tools/draw_wiring.py)) **and a no-kit version too,** like the intro course's [traffic lights without wires](../1%20-%20Microbit%20and%20Makecode%20Blocks/traffic_lights.md#no-kit-today-traffic-lights-without-wires): for when the kit hasn't arrived, isn't enough to go round, or someone's left without a set. In this course, the micro:bit only track is the no-kit version of everything

## Before the course
- **Ask the Club Manager to send families the [start page](handout.md) link.** Only the Club Manager contacts families (safeguarding rules), so don't email them yourself.

## Saving work (no accounts needed)
- MakeCode saves projects in the browser on that laptop. That's fine if the laptops aren't wiped, but don't rely on it.
- Each week is its own small project, so nobody *needs* last week's work.
- If a student wants to keep going at home: click **Share** to get a short link (like `makecode.com/_AbC123`) and copy it onto a piece of paper to take home. It opens again in MakeCode at home, no account required.
- The micro:bit Python editor (week 6) has no share link: **Save** downloads a file that stays on the laptop. The week 6 programs are short, so students can copy them onto paper, or their family can take a photo of the screen at pickup.

## Two kinds of "Python", and why that's OK
MakeCode's Python is a slightly special version that maps exactly onto blocks (`basic.show_string("Hi")`). The official micro:bit Python editor uses MicroPython, which is closer to the Python you'd use on a laptop (`display.scroll("Hi")`).

The shape is the same (indentation, `if`, `for`, variables, functions); just the names of things differ. We hold back MicroPython until week 6 so it's a "level up" moment, and so students learn the most useful lesson of all: **different libraries name things differently, and you can look them up.**

## A note on words
Two small habits that save awkward moments (the same as in the [Intro Scratch Course](../../Intro%20Scratch%20Course/teacher_guide.md#a-note-on-words)):
- **Say "they" when talking about a student**, or just use their name. It's easy to guess wrong from hair or clothes, and "they" is never wrong.
- **Say "your family" rather than "your mum and dad"** or "your parents". Students get picked up by grandparents, one parent, carers, older brothers and sisters, or live in two homes. "Your family" fits all of them.

These are habits, not rules to get told off about. If "ask your mum" slips out, don't worry, just carry on.

## Links
- MakeCode for micro:bit: https://makecode.microbit.org/
- micro:bit Python editor (MicroPython): https://python.microbit.org/
- MakeCode Python reference: https://makecode.microbit.org/reference
- MicroPython micro:bit docs: https://microbit-micropython.readthedocs.io/
- Cheat sheet for students: [cheatsheet.md](cheatsheet.md)
