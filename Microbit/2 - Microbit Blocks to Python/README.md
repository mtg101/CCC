# micro:bit Blocks to Python
![Under construction](../under_construction.svg)

> **Work in progress.** A first draft, not yet refined or tried in class, and the code samples haven't been tested yet (see [PLAN.md](../../PLAN.md)).

A 6-week follow-on course that builds on the MakeCode Blocks students already know. MakeCode can flip any project between Blocks and Python, so students start by looking at their own block programs as Python, then gradually start typing it themselves. For students who've done [Intro to micro:bit with MakeCode Blocks](../1%20-%20Microbit%20and%20Makecode%20Blocks/README.md) (or lots of Scratch).

It needs **no kit** beyond micro:bits: no breadboards or screens. It's one of two ways on from the Blocks course: this one for students who want to type code, and [micro:bit Inventors](../3%20-%20Microbit%20Inventors/README.md) for students who'd rather build things on a breadboard, staying in Blocks. Each class sticks to one language, so students can help each other. Python on the breadboard comes later, in [Python Inventors](../4%20-%20Python%20Inventors/README.md), where the two meet.

Quick top link: https://github.com/mtg101/CCC

Student start page: [students.md](students.md), with one handout a week ([Week 1](week_1.md) to [Week 6](week_6.md)), each with its own short link (`mb2-1` to `mb2-6`) and TV page.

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
Same shape every week, as suggested in learnings.md. No big speeches.

**Arriving (people trickle in, that's fine)**
- "Come in, grab a laptop and a micro:bit, open this week's page (short link on the TV). Today we're making X." That's the whole intro. About 30 seconds.
- Each session's quick win works in the simulator, so nobody waits for a micro:bit or a USB cable to see something happen.

**1. Fast feedback: Quick win**
- A small thing everybody can get working in 10-15 minutes, built in blocks first and then flipped to Python (later in the course: Python first).
- Test it in the simulator, then download it to a real micro:bit.

**2. Understand it: Change it**
- Every session has a few "change it" questions. The answer is always: find the line of Python, change it, test it.
- This is the bit that matters most. We want students to realise *they* are in charge of what the code does, not just following instructions.
- Helpers: walk round asking "what would you change?" and "which line do you think does that?"

**3. Get creative: Challenge**
- Ideas for students who finish early, or for at home. Mixed ability is normal, so challenges should keep the fast ones busy without the slower ones feeling behind.

**Show your family (last 5 minutes)**
- No show and tell to the class: it leaves students who are behind feeling bad. Instead, encourage students to show their family what they made at pickup. Real micro:bits are great for this because you can hand them over.

**Arriving late or missing a week**
- Each week is its own small project, so a missed week doesn't matter, and a latecomer starts on the same quick win as everyone else.
- Week 5 is in pairs: a latecomer pairs with another latecomer, joins a pair as a three (same group number), or uses a helper's micro:bit as their partner.

**Helping**
- The [Assistant's guide](../../Intro%20Scratch%20Course/assistant_guide.md) for the Intro Scratch Course works here too: let them drive, ask what they're trying to do, and watch for the quiet ones.

## The six sessions
Full plans, helper notes and common bugs: [sessions.md](sessions.md).

| Week | Title | Big idea | Python bits |
|---|---|---|---|
| [1](week_1.md) | [Same Code, Three Languages](week_1.md) | Blocks, Python and JavaScript are the same program | Flipping views, reading code |
| [2](week_2.md) | [Typing Is Coding](week_2.md) | Write Python yourself, and learn to fix your own bugs | Events, `def`, indentation, error messages |
| [3](week_3.md) | [Keeping Score](week_3.md) | Variables and decisions with the micro:bit's sensors | Variables, `if` / `elif` / `else`, `global` |
| [4](week_4.md) | [Loops Save Typing](week_4.md) | Loops and lists make text quicker than blocks | `for`, `range`, lists |
| [5](week_5.md) | [Talking micro:bits](week_5.md) | Radio messages, written in Python first | Radio, sending numbers and strings, functions |
| [6](week_6.md) | [Real Python](week_6.md) | No blocks to fall back on: the micro:bit Python editor | `from microbit import *`, `while True`, `import random` |

## What you need
- Laptops with Chrome or Edge (so WebUSB downloads work, no drag-and-drop needed)
- micro:bits and USB cables, ideally one per student, or at least one per pair
- Battery packs if you want micro:bits to go home with families for the showcase
- That's all: no breadboards, screens or other kit. Breadboard lessons belong in micro:bit Inventors (Blocks) or Python Inventors, so the Python and the wiring aren't both new at once

## Before the course
- **At most 12 students in a class** (safeguarding rules). One micro:bit each, so 12 plus 2 spares (the club's micro:bits, see [CUPBOARD.md](../../CUPBOARD.md)).
- **Ask the Club Manager to send families the [start page](students.md) link.** Only the Club Manager contacts families (safeguarding rules), so don't email them yourself.

## Before each class
Set up the laptops before students arrive. They're the school's, and live in the charging trolley, which can't come to the tables, so a laptop that runs out in class can't go back in.
1. **Check each laptop's battery.** If one is low, leave it in the trolley to charge and take another.
2. **Log in** and open this week's page in Chrome or Edge.
3. **Put the club's USB-C laptop chargers out** (once we have them: see [CUPBOARD.md](../../CUPBOARD.md#to-buy-for-the-club)), ready for any laptop that runs low during class.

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

## After this course
- **[Python Inventors](../4%20-%20Python%20Inventors/README.md)** (a first draft): the breadboard parts from micro:bit Inventors, coded in Python. Students from this course are ready for it: they're paired with students from micro:bit Inventors, who know the wiring.
- **[micro:bit Robotics](../5%20-%20Microbit%20Robotics/README.md)** (a placeholder, still an idea): robots that drive and see, in Blocks or Python.
- **[micro:bit Inventors](../3%20-%20Microbit%20Inventors/README.md)**: if they want to try real circuits, it's in Blocks, so it's easy going for a Python student.
- At home: [MakeCode](https://makecode.microbit.org/) and the [micro:bit Python editor](https://python.microbit.org/) both run in the simulator for free, no micro:bit needed.

## Links
- MakeCode for micro:bit: https://makecode.microbit.org/
- micro:bit Python editor (MicroPython): https://python.microbit.org/
- MakeCode Python reference: https://makecode.microbit.org/reference
- MicroPython micro:bit docs: https://microbit-micropython.readthedocs.io/
- Cheat sheet for students: [cheatsheet.md](cheatsheet.md)
