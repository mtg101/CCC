# Planning status
Where each course's planning has got to, and what's still to do. Back to the [README](README.md).

Update this when something moves on. Take things off once they're done (git history keeps the record).

## Focus: done by the end of 2026
This has to be ready to run by **31 December 2026**. Everything else is on hold until it is.

- **[Microbit 1: MakeCode Blocks](#microbit-1-makecode-blocks)**: agree the 6-week plan, finalise the BOM, check the cupboard, then **order the kit**: now only Week 6's light strips and crocodile leads, about £40–70. Order early: Christmas post is slow.

Done: the first pass of the [Intro Scratch Course](#intro-scratch-course) (December 2026).

Parked until then: Microbit 2, everything in [Other Courses](Other%20Courses/IDEAS.md), and the concepts.

## At a glance
| Course | Status | Next step |
|---|---|---|
| [Scratch 2026-11](Scratch%202026-11/README.md) | Ran in November 2026 | Done. Its [learnings](Scratch%202026-11/learnings.md) feed every other course. |
| [Intro Scratch Course](Intro%20Scratch%20Course/README.md) | First pass done (December 2026): guides, 19-lesson library, example course | Iterate when feedback comes in from the club |
| [Microbit 1: MakeCode Blocks](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/README.md) | 6 weeks written, with a handout and short link per week. Week 6 is light strips on crocodile clips (no breadboards). Kit not bought | Feedback from the one-off micro:bit class (12 December), agree the 6-week plan, then finalise the [BOM](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/BOM.md) |
| [Festive lights](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/christmas_lights.md) | Written as an at-home project; now also the whole of Week 6 | Buy one strip and test a short piece clipped to a micro:bit |
| [Microbit 2: Blocks to Python](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/README.md) | Reworked as micro:bit only (no kit), with a handout and short link per week. Code not yet tested | Test the code samples (see its to-dos) |
| [Other Courses](Other%20Courses/IDEAS.md) | Ideas only, now including [micro:bit Inventors](Other%20Courses/IDEAS.md#microbit-inventors-a-whole-course-on-the-breadboard) (the breadboard course: its kit, about £205, only bought if we run it) | Pick one or two to plan properly |

## Intro Scratch Course
Written: [README.md](Intro%20Scratch%20Course/README.md) (start here), [teacher_guide.md](Intro%20Scratch%20Course/teacher_guide.md), [assistant_guide.md](Intro%20Scratch%20Course/assistant_guide.md), the [lesson library](Intro%20Scratch%20Course/library.md), the [example course](Intro%20Scratch%20Course/example_course.md) and [handout.md](Intro%20Scratch%20Course/handout.md) (student handout for the example course).

Different teachers will run this, so teachers can pick any 6 lessons from the library, or use the example course.

**First pass done (December 2026).** I'll come back and iterate on it when I get feedback from the club: from teachers and assistants who run it, and from the students. The open items below can wait until then.

To do:
- [ ] **Find more lessons for the library:** look for good tutorials elsewhere (Scratch's own tutorials at https://scratch.mit.edu/ideas, and others), and recheck the Raspberry Pi catalogue for new **one screen** (`editor-`) projects.

## Microbit 1: MakeCode Blocks
Written: [README.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/README.md) (helper plan), [students.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/students.md) and a handout per week ([week_1.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/week_1.md) to week_6.md, short links mb1-1 to mb1-6), [KIT.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/KIT.md) (what each week uses), and a draft shopping list in [BOM.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/BOM.md).

To do, in this order:
- [ ] **Use what we learn from Class 5 of [Scratch 2026-11](Scratch%202026-11/lessons.md#class-5---december-12th-no-class-dec-5th)** (12 December): a one-off micro:bit taster that runs emoji, name badge, buttons and sounds, dice, a pick-and-choose of sensors (light, clap, touch), then radio. Write down how far students got, which sensors they picked and what they got stuck on, in its [learnings](Scratch%202026-11/learnings.md), and use that to set the pace of the 6 weeks.
- [ ] **Agree the 6-week plan.** The README has the plan. Decide whether it changes before buying anything:
  - Decided (9 December 2026): **Week 6 is light strips on crocodile clips, no breadboards.** About £40 for the class instead of about £190. The breadboards, LEDs, buttons, traffic lights and screens only get bought if we run [micro:bit Inventors](Other%20Courses/IDEAS.md#microbit-inventors-a-whole-course-on-the-breadboard), which uses them every week. Both lists are in the BOM.
  - One kit per student, or per pair? This roughly halves the bill.
- [ ] **Finalise the [BOM](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/BOM.md)** to match, then update KIT.md so the two agree.
- [ ] Check the cupboard: count micro:bits, battery packs, USB cables, crocodile clips, any leftover LEDs, resistors and buttons. (Done: the micro:bits are all V2, so the V2-only tutorials and the speaker, microphone and touch logo can all be used.)
- [ ] Test every USB cable is a **data** cable and label the good ones.
- [ ] Order the kit.
- [ ] Helper prep: cut the strips into pieces with their clips, and set one up running a rainbow to show at the start.

## Festive lights (micro:bit NeoPixels)
Written: [christmas_lights.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/christmas_lights.md), an at-home project for students who get a micro:bit as a present. Now also the whole of Microbit 1's Week 6, on a short piece of strip clipped to the micro:bit, so it's part of the end-of-2026 focus.

To do:
- [ ] Test the blocks and the Python / MicroPython samples on a real WS2812 strip (our micro:bits are all V2), and Week 6's traffic lights on the strip (week_6_kit.md: are the block names right, and is orange a good amber?).
- [ ] Test one ~10-light piece: does it run from the micro:bit's 3V at brightness 40 or less? How do the crocodile clips connect best: to the strip clip's wires, or straight to the strip's pads? On the micro:bit side it's the big pins, like the at-home diagram (no breakout this week). Then check the in-class wiring in christmas_lights.md matches.
- [ ] Does a short piece need a resistor in the data line? christmas_lights.md says it's optional (330 Ω). The Blocks course no longer buys the resistor kit, so test a piece without one.
- [ ] Mention it to students in the last class before the holidays.

## Microbit 2: Blocks to Python
Written: [README.md](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/README.md), helpers' [session plans](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/sessions.md), the student [course page](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/handout.md) with one handout a week ([week_1.md](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/week_1.md) to [week_6.md](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/week_6.md), short links `mb2-1` to `mb2-6`), and the [cheat sheet](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/cheatsheet.md).

**No kit, ever (decided 9 December 2026).** Just micro:bits. The OLED "kit track" is dropped (its lessons never really used the screen), and kept as [notes](Other%20Courses/Python%20Inventors/oled_sessions_notes.md) for the later Python Inventors idea. After the Blocks course, students go on to this course (Python) or micro:bit Inventors (the breadboard, in Blocks): one language per class. Runs after Microbit 1.

To do:
- [ ] Test every code sample: the MakeCode Python ones in MakeCode (and flip each to Blocks to check it converts), the Week 6 ones in https://python.microbit.org/. Then on a real micro:bit. Fix the weekly handouts and sessions.md together.
- [ ] Check the cheatsheet matches what the sessions actually use.
- [ ] Time each week: is there enough for the fast ones, and is the Goal short enough for everyone?

## Other Courses
Ideas only, in [IDEAS.md](Other%20Courses/IDEAS.md).

- **Vibe Coding, Proper Development, and Vibe Coding for Proper Development:** now three separate ideas. Vibe Coding is a game each; Proper Development is no AI, changing a ready-made game by hand; the combined one is a shared class game with pull requests, branches between classes and teacher-only merge. Before planning:
  - [ ] Pick which of the three to run first.
  - [ ] Find an AI coding tool that's OK for the age group (most need accounts and are 13+), or settle on the "helper drives the AI on the big screen" format.
  - [ ] Safeguarding sign-off.
  - [ ] Pick a source control option kids can use without a command line.
  - [ ] **Timed dry run:** build the six weeks' games at home with the actual tool and model, and time each change. Most need to come back in under ~2 minutes to fit a 1-hour class (see "Will it fit in an hour?" in [IDEAS.md](Other%20Courses/IDEAS.md#vibe-coding-making-things-with-ai)).
- **8-Bit Retro Coding:** pick one machine (Spectrum or C64) when it's planned.
- **Python Inventors** (Python on the breadboard, after Blocks to Python or Inventors) and **micro:bit Robotics** (robots on floor mats; the cost per student is the problem): ideas for after Inventors. Python Inventors has a head start in the [OLED notes](Other%20Courses/Python%20Inventors/oled_sessions_notes.md).
- **micro:bit Inventors:** a whole micro:bit course on the breadboard, so the kit we're buying gets used for more than one week a course. In MakeCode Blocks, after the intro course. Next to plan (agreed 9 December 2026), in `Microbit/3 - Microbit Inventors`. Before planning: decide whether to buy the cheap extras (light sensors, potentiometers, servos) along with the main kit order.
  - [ ] Check one OLED screen with the MakeCode Blocks extension before ordering (does the simulator show it? how long does wiring take?), with pins 19 and 20 fitted by hammer headers. The questions are listed in the [Python Inventors notes](Other%20Courses/Python%20Inventors/oled_sessions_notes.md).
  - [ ] **When we plan it, move the breadboard material out of Microbit 1's folder into it:** [traffic_lights.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/traffic_lights.md), the breadboard diagrams in `diagrams/` (`breadboard_inside`, `traffic_1_one_led`, `traffic_2_breadboard`, `oled`, each SVG and PNG), the real-board photo, GIF and video (`leds_breadboard.jpg`, `.gif`, `.mp4`), and the BOM's Inventors section. Fix every link to them, and decide where `tools/draw_wiring.py` lives (it draws the diagrams for every course). (Blocks to Python has none now.)
- [ ] Pick one or two ideas to plan properly. IDEAS.md suggests Make Music with Code and 8-Bit Retro first.
- **Concepts**, not yet courses: [Science Ninja Team Gatchaman](Other%20Courses/Science%20Ninja%20Team%20Gatchaman/CONCEPT.md) (group projects for kids the standard lessons don't grab) and [Butlerian Jihad](Other%20Courses/Butlerian%20Jihad/CONCEPT.md) (offline / mesh-network sessions).
- **Butlerian Jihad classes:** two drop-in classes for when the internet's down and class is still on, in [classes.md](Other%20Courses/Butlerian%20Jihad/classes.md). Get ready before it happens:
  - [ ] Pack the kit box, and print the page, the register, the "next time" sheet, cipher wheels and a Morse chart.
  - [ ] Ask the Club Manager to tell families class still runs when the internet's down, and to keep a printed list of emergency contacts and allergies.
  - [ ] Agree with the school: the camp stove indoors, and what happens if the building's closed.
  - [ ] Flash micro:bits with a radio messenger, and install MakeCode's offline app on the teacher's laptop.

## All courses
- **Handouts as real web pages? Not for now (decided 9 December 2026).** The short links and TV pages already run on GitHub Pages (`mtg101.github.io/CCC`), so handouts could be real web pages too: nicer looking, and they could be interactive. But Markdown on GitHub is good enough, easy to keep up by hand, and students seeing GitHub itself is a good thing. Think again if we ever need handouts that are more interactive or complex than Markdown can do.
