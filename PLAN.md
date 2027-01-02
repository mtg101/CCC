# Planning status
What's still to do, course by course: one line each, linking to the detail. Back to the [README](README.md).

Only future work goes here. Take things off once they're done (git history keeps the record). Detail lives on the course's own pages (its README, guide, KIT, BOM and device tests), not here.

## Focus: Blocks to Python, run at least twice
**Decided 29 December 2026:** Blocks to Python runs at least twice before the club runs a follow-on course. The follow-on is [micro:bit to Pico](#microbit-2-microbit-to-pico) (Python Hackers until 1 January 2027): a plan for now, with nothing bought for it until then.

| Course | Next step |
|---|---|
| [micro:bit 1: Blocks to Python](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md) | Ready to run. **Next:** Kuro tries the newer parts on real kit (the four breadboard builds) and reads Week 4 through |
| [The club's website](#the-clubs-website) | **Next, after Blocks to Python's review:** Kuro reviews it. Some of it is out of date |
| [micro:bit 2: micro:bit to Pico](Microbit/2%20-%20Microbits%20-%20Microbit%20to%20Pico/README.md) | **A plan, on hold** until Blocks to Python has run at least twice. Weeks 1 and 2 (the micro:bit on a breadboard) are drafted; Weeks 3 to 6 (the Pico, then C) are a sketch. **Next:** Kuro looks through a Pico kit and tries a web editor on a school laptop. Its kit is about £196 so far, with Week 5's part not chosen |
| [Other Courses](Other%20Courses/IDEAS.md) | Pick one or two to plan properly |

## micro:bit 1: Blocks to Python
[Course README](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md) (short links mb-btp-1 to 6). Planned and ready to run. What's left is trying the newer parts on real kit, and a few small jobs.

**For Kuro, on real kit** (what to try is listed in [device_tests.md](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/device_tests.md)):
- [ ] **The four [breadboard builds](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/device_tests.md#the-breadboard-stretches-written-30-december-2026) in More:** the [motion sensor](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/tutorials/w2_motion_sensor.md) (Week 2), the [colour knob](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/tutorials/w3_colour_knob.md) (Week 3), [spy on a remote control](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/tutorials/w4_spy_on_a_remote.md) (Week 4) and the [tiny screen](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/tutorials/w5_tiny_screen.md) (Week 5). The code passes in the editors; none of the circuits has been built.
- [ ] **Read Week 4 through** (rewritten as spies, 29 December 2026).
- [ ] **Bring Week 2's makings:** kitchen foil (plain, not non-stick), 7 small boxes with lids, card, masking tape, scissors and Blu Tack.

**Waiting on stock** (Kuro's asked The Pi Hut to tell him):
- **Velostat** (one £4.90 sheet): a stretch for Week 2, a square between the pressure pad's foils, read with **analog read pin**, so the alarm knows how hard it's pressed. Not written. To try when it comes: its 10 kΩ resistor held between two crocodile clips, and without.

## The club's website
New, 2 January 2027: Kuro's noticed some of the club's website is out of date, and other problems. After Blocks to Python's review above.
It isn't ours to change, so the findings are kept in [Club/website](Club/website/README.md) and passed on.
- [ ] **Write down Kuro's [observations](Club/website/observations.md):** what he's noticed so far, as rough notes.
- [ ] **Agree [the reviewers](Club/website/README.md#the-reviewers-a-draft-to-agree):** a draft set of eight, some new for a website (security and privacy, accessibility, a fact checker).
- [ ] **Fill in [the website's page](Club/website/README.md):** who looks after it, and how changes get made.
- [ ] **Claude reviews the website** as each reviewer, and checks Kuro's observations: what's out of date, wrong, broken or missing (the courses as they are now). Findings go in the [January 2027 review](Club/website/review_2027-01.md); safeguarding's and security's go straight to the Club Manager.
- [ ] **Pass the findings on** to whoever looks after the website.

## micro:bit 2: micro:bit to Pico
[Course README](Microbit/2%20-%20Microbits%20-%20Microbit%20to%20Pico/README.md) (short links mb-pico, mb-pico-1 and mb-pico-2). **A plan, not a course yet, and on hold** (decided 29 December 2026: Blocks to Python runs at least twice first, and nothing more is bought for this one until then).

**Decided 1 January 2027:** Python Hackers becomes micro:bit to Pico. Most of what was best in it had gone into Blocks to Python, and what was left wasn't enough for a course. The new one is a journey in three steps: real circuits on the micro:bit with a breadboard and a tiny screen (Weeks 1 and 2, which were Python Hackers' and are drafted), the same circuits on the club's Raspberry Pi Picos in standard MicroPython (Weeks 3 and 4), then something a micro:bit can't do (Week 5: a bigger colour screen is the favourite) and something Python is too slow for, in C (Week 6). **Nothing is installed on the school's laptops,** so every editor is a web page first; the club's Raspberry Pis are the fallback, when the club's Python course isn't using them. The plan, with its open questions, is on the [course page](Microbit/2%20-%20Microbits%20-%20Microbit%20to%20Pico/README.md#the-plan-and-whats-still-open).

The robot and hacking weeks (Python Hackers' Weeks 3 to 6) are [parked](Microbit/2%20-%20Microbits%20-%20Microbit%20to%20Pico/python_hackers/README.md), in no course, with their code still tested. Kuro's own robot, breadboard and screen are still shown as demos in Blocks to Python.

**To find out first** (Kuro, with one Pico kit and a school laptop; the list is in [device_tests.md](Microbit/2%20-%20Microbits%20-%20Microbit%20to%20Pico/device_tests.md#the-pico-to-find-out-before-weeks-3-to-6-are-written)):
- [ ] **What's in the club's [10 Pico kits](CUPBOARD.md#raspberry-pi-pico-kits-10-counted-12-december-2026):** the bag of small parts, and that all 10 match.
- [ ] **A web editor for the Pico on a school laptop:** does ViperIDE find a real Pico and run a blink, and do the school's filters let it through?
- [ ] **C with nothing installed:** can a program compiled in the browser (Wokwi) go onto a real Pico? If not, Week 6 is a class on the club's Raspberry Pis, or stays in Python (MicroPython can compile one function at a time).
- [ ] **The club's Raspberry Pis:** which model, what's on them, and when the Python course uses them. Ask the other teachers.

**To decide:**
- [ ] **Week 5:** which of the [ideas](Microbit/2%20-%20Microbits%20-%20Microbit%20to%20Pico/README.md#week-5-what-a-microbit-cant-do) (a colour screen, two things at once, pretending to be a keyboard, lots of lights), and if it's the screen, which one: it goes on the BOM once it's picked.
- [ ] **Week 6:** what the C program races Python at, once Week 5 is known.
- [ ] **What to bring back from the parked weeks,** if anything, as Pico versions: the safe, the burglar alarm and infrared remotes were the best of them, and Kuro already has some of the parts.

**To write, after that:**
- [ ] **Weeks 3 to 6:** handouts and tutorial pages, wiring diagrams for the Pico's breadboard (a Pico for `draw_wiring.py` to draw), a screen driver for the Pico, and their notes in the assistant guide.
- [ ] **Testing the Pico's code automatically:** the code tests use python.microbit.org's simulator, which doesn't do Picos.
- [ ] **Taking Pico code home:** the take-your-code-home page takes any text; the steps for opening it at home (Wokwi, probably) need writing.
- [ ] **Weeks 1 and 2, lightly:** students arrive from Blocks to Python having done more than these pages assume (some have used a breadboard in More); and Week 2's driver talk should set up Week 4's.

**Weeks 1 and 2 on real parts** ([device_tests.md](Microbit/2%20-%20Microbits%20-%20Microbit%20to%20Pico/device_tests.md#weeks-1-and-2-on-a-5609)): the screen's driver, the knob's holes on the breadboard, and each circuit, with the [test kit](Microbit/2%20-%20Microbits%20-%20Microbit%20to%20Pico/PURCHASES.md) Kuro bought on 28 December 2026 (not charged to the club; what's left goes to the club).

**The kit** ([BOM](Microbit/2%20-%20Microbits%20-%20Microbit%20to%20Pico/BOM.md)): about £196 so far (ask for £220), for 7 breadboards that take a micro:bit, lights, buttons, knobs and tiny screens. The Picos are the club's own. Not ordered until the course is off hold and Weeks 3 to 6 are written.
- [ ] **Then finalise the BOM and order the kit:** count what's left of the test kit first.
- [ ] **Kuro reviews the course**, every week, as a student and as an assistant.

**Later, maybe:**
- [ ] **More light strips:** Blocks to Python keeps its 7 strips whole, and this course borrows them for a More challenge in Week 1. For strips in its main steps, buy new ones to cut into pieces, with the 25 strip clips already in the [cupboard](CUPBOARD.md). Not decided.
- [ ] **Ideas for extras,** collected for Python Hackers: [IDEAS.md](Microbit/2%20-%20Microbits%20-%20Microbit%20to%20Pico/python_hackers/IDEAS.md) (28 December 2026). Nothing decided, bought or tested.
- [ ] **Count the club's box of batteries** (Kuro, at the club), and put the count in [CUPBOARD.md](CUPBOARD.md). No course needs them now the robots are parked.
- [ ] **Idea: how sound works**, trying headphones and different speakers (USB, plain, piezo) on the micro:bit's pins. It bends the "nothing the micro:bit already has" rule; check what's safe to wire straight to a pin.

## Other Courses
Ideas only, in [IDEAS.md](Other%20Courses/IDEAS.md).
- **8-Bit Retro Coding:** pick one machine (Spectrum or C64) when it's planned.
- **Concepts:** [Science Ninja Team Gatchaman](Other%20Courses/Science%20Ninja%20Team%20Gatchaman/CONCEPT.md) and [Butlerian Jihad](Other%20Courses/Butlerian%20Jihad/CONCEPT.md).
- [ ] **Butlerian Jihad classes** (for when the internet's down): get ready before it happens, with its [checklist](Other%20Courses/Butlerian%20Jihad/classes.md#before-it-ever-happens).

### Vibe Coding and Proper Development
A [sketch](Other%20Courses/Vibe%20Coding%20and%20Proper%20Development/course_sketch.md), parked. Before it becomes a course:
- [ ] **Safeguarding:** the Club Manager signs off the sketch's [safeguarding notes](Other%20Courses/Vibe%20Coding%20and%20Proper%20Development/course_sketch.md#safeguarding-to-check-before-anythings-planned) and the [families page](Other%20Courses/Vibe%20Coding%20and%20Proper%20Development/families.md), shared before anyone signs up.
- [ ] **Enough adult assistants:** one per table of two teams of three.
- [ ] **A timed dry run at home** with Claude Code: the class game through six weeks, timing each change, including the test and publishing workflows (kept as the assistants' fallback).
- [ ] **Help with the AI cost:** agree with the Club Manager who pays and how it reaches a family discreetly; check the sign-up form mentions it.
- [ ] **Recheck the Claude Pro price** before it's advertised (about £18 a month, December 2026).
- [ ] **A GitHub organisation for the club,** set up for Gitflow, with branch protection, Actions, Pages and interaction limits.
- [ ] **The clips:** short, carefully chosen clips of KTBT and WAISAD.

## All courses
- [ ] **Difficulty labels on tutorials and challenges** (Kuro, 21 December 2026): words, not stars (decided 21 December 2026), so students pick their level. Agree the words (like Easy, Medium, Tricky), then course by course.
- [ ] **Licences:** ask Tom to put his OK for the Scratch checkpoints skill in writing and pick a licence (GPL-3.0 would match). Check where these pictures came from: `Other Courses/Butlerian Jihad/chat_mesh.jpg`, `country_mesh.jpg`, `local_mesh.jpg`, `Scratch 2026-11/noits.png`, and micro:bit to Pico's `leds_breadboard.jpg` and `.gif`.
- **Kuro reviews every course Claude helped write, before it runs:** each page as a student and as an assistant, against [learnings.md](Scratch%202026-11/learnings.md) and [CLAUDE.md](CLAUDE.md). Still to do: micro:bit to Pico (once it's written), and each new course.
