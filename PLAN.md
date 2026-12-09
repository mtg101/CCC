# Planning status
Where each course's planning has got to, and what's still to do. Back to the [README](README.md).

Update this when something moves on. Take things off once they're done (git history keeps the record).

## Focus: done by the end of 2026
This has to be ready to run by **31 December 2026**. Everything else is on hold until it is.

- **[Microbit 1: MakeCode Blocks](#microbit-1-makecode-blocks)**: agree the 6-week plan, finalise the BOM, check the cupboard, then **order the kit**. Order early: Christmas post is slow.

Done: the first pass of the [Intro Scratch Course](#intro-scratch-course) (December 2026).

Parked until then: Microbit 2, everything in [Other Courses](Other%20Courses/IDEAS.md), and the concepts.

## At a glance
| Course | Status | Next step |
|---|---|---|
| [Scratch 2026-11](Scratch%202026-11/README.md) | Ran in November 2026 | Done. Its [learnings](Scratch%202026-11/learnings.md) feed every other course. |
| [Intro Scratch Course](Intro%20Scratch%20Course/README.md) | First pass done (December 2026): guides, 19-lesson library, example course | Iterate when feedback comes in from the club |
| [Microbit 1: MakeCode Blocks](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/README.md) | 6 weeks written, kit not bought | Feedback from the one-off micro:bit class (12 December), agree the 6-week plan, then finalise the [BOM](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/BOM.md) |
| [Festive lights](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/christmas_lights.md) | Written as an at-home project; now also the second half of Week 6 | Test a short piece on the 5609, then write the in-class wiring |
| [Microbit 2: Blocks to Python](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/README.md) | Written, in two tracks: kit (with an OLED screen) or micro:bit only | Test all the code samples, and check the kit track on one screen |
| [Other Courses](Other%20Courses/IDEAS.md) | Ideas only | Pick one or two to plan properly |

## Intro Scratch Course
Written: [README.md](Intro%20Scratch%20Course/README.md) (start here), [teacher_guide.md](Intro%20Scratch%20Course/teacher_guide.md), [assistant_guide.md](Intro%20Scratch%20Course/assistant_guide.md), the [lesson library](Intro%20Scratch%20Course/library.md), the [example course](Intro%20Scratch%20Course/example_course.md) and [handout.md](Intro%20Scratch%20Course/handout.md) (student handout for the example course).

Different teachers will run this, so teachers can pick any 6 lessons from the library, or use the example course.

**First pass done (December 2026).** I'll come back and iterate on it when I get feedback from the club: from teachers and assistants who run it, and from the students. The open items below can wait until then.

To do:
- [ ] **Find more lessons for the library:** look for good tutorials elsewhere (Scratch's own tutorials at https://scratch.mit.edu/ideas, and others), and recheck the Raspberry Pi catalogue for new **one screen** (`editor-`) projects.

## Microbit 1: MakeCode Blocks
Written: [README.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/README.md) (helper plan), [students.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/students.md) and a handout per week ([week_1.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/week_1.md) to week_6.md, short links mb1-1 to mb1-6), [KIT.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/KIT.md) (what each week uses), [traffic_lights.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/traffic_lights.md), and a draft shopping list in [BOM.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/BOM.md).

To do, in this order:
- [ ] **Use what we learn from Class 5 of [Scratch 2026-11](Scratch%202026-11/lessons.md#class-5---december-12th-no-class-dec-5th)** (12 December): a one-off micro:bit taster that runs emoji, name badge, buttons and sounds, dice, a pick-and-choose of sensors (light, clap, touch), then radio. Write down how far students got, which sensors they picked and what they got stuck on, in its [learnings](Scratch%202026-11/learnings.md), and use that to set the pace of the 6 weeks.
- [ ] **Agree the 6-week plan.** The README has the plan. Decide whether it changes before buying anything:
  - Decided: the Kitronik 5609 breakout breadboard for the traffic lights, and crocodile clips too (they make the strips easy, and they're generally useful). Week 6 does traffic lights, then NeoPixel tree lights.
  - Do breadboards / breakouts come in earlier than Week 6 (e.g. a button or LED week)? We're buying buttons: what are they for?
  - One kit per student, or per pair? This roughly halves the bill.
- [ ] **Finalise the [BOM](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/BOM.md)** to match, then update KIT.md so the two agree.
- [ ] Check the cupboard: count micro:bits, battery packs, USB cables, crocodile clips, any leftover LEDs, resistors and buttons. (Done: the micro:bits are all V2, so the V2-only tutorials and the speaker, microphone and touch logo can all be used.)
- [ ] Test every USB cable is a **data** cable and label the good ones.
- [ ] Order the kit.
- [ ] Helper prep: build one demo set (traffic lights and a strip piece) on the Kitronik 5609, and cut the strips into pieces with their clips.

## Festive lights (micro:bit NeoPixels)
Written: [christmas_lights.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/christmas_lights.md), an at-home project for students who get a micro:bit as a present. Now also the second half of Microbit 1's Week 6, on a short piece of strip, so it's part of the end-of-2026 focus.

To do:
- [ ] Test the blocks and the Python / MicroPython samples on a real WS2812 strip (our micro:bits are all V2).
- [ ] Test one ~10-light piece: does it run from the micro:bit's 3V at brightness 40 or less? How do the crocodile clips connect best: to the strip clip's wires, or straight to the strip's pads? And on the micro:bit side: unplug it from the breakout and clip the big pins (like the at-home diagrams), or clip the breakout's header pins (pin 0 is the red traffic light, so maybe pin 8)? Then write the in-class wiring in christmas_lights.md, with a diagram in tools/draw_wiring.py.
- [ ] Make the data-line resistor the same everywhere: the BOM says 470 Ω, christmas_lights.md says 330 Ω (the resistor kit has both).
- [ ] Mention it to students in the last class before the holidays.

## Microbit 2: Blocks to Python
Written: [README.md](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/README.md), session plans [with the breadboard kit](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/sessions_kit.md) and [micro:bit only](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/sessions_microbit_only.md), [handout.md](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/handout.md), [cheatsheet.md](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/cheatsheet.md).

To do:
- [ ] **Sort out the two tracks first: the lessons never actually use the OLED screens.** The kit track is meant to use a screen every week, but the weekly lessons don't really. Rework the session plans (and handout) so the kit track really uses the screen, or rethink the two tracks. Then give the course one student handout per week, like Microbit 1, with short links mb2-1 to mb2-6 (already live, pointing at handout.md for now). Weeks that differ with and without the screen kit get a general page plus separate kit and no-kit handouts, each with its own short link (like Microbit 1's Week 6: `mb1-6`, `mb1-6-kit`, `mb1-6-nokit`).
- [ ] Test every code sample: the MakeCode Python ones in MakeCode (and flip each to Blocks to check it converts), the Week 6 ones in https://python.microbit.org/. Then on a real micro:bit.
- [ ] Check the cheatsheet matches what the sessions actually use.
- [ ] Runs after Microbit 1. The micro:bit only track needs no extra kit; the kit track reuses the intro course's kit and adds the OLED screens.
- Now two tracks (decided 6 December 2026): a **kit track** with an OLED screen on the breadboard from Week 1, and a **micro:bit only** track. Two separate session plans: [sessions_kit.md](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/sessions_kit.md) and [sessions_microbit_only.md](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/sessions_microbit_only.md), with the wiring diagram (`oled` in tools/draw_wiring.py) and the screens costed in the intro course's [BOM](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/BOM.md#oled-screens-for-the-blocks-to-python-kit-track).
- [ ] **Check the kit track on one screen before ordering** (buy one, solder pins 19 and 20 on Russell's 5609):
  - Does the MakeCode **simulator** show the OLED? Probably not: then the kit track loses the "see it in the simulator first" fast feedback, and needs a real micro:bit and screen to see anything. Decide if that's OK, or if the first goal each week should still show something on the 5×5 screen too.
  - Does the **SSD1306_OLED** extension work with this screen, and does MakeCode's Python view give the names used in sessions_kit.md (`OLED.write_string_new_line` and so on)?
  - How many lines of text fit before it runs off the bottom (sessions_kit.md assumes 8, in Week 5's chat)?
  - **Week 6, MicroPython:** do Kitronik's `ssd1306.py` and `ssd1306_text.py` work with this screen on python.microbit.org (they're written for Kitronik's own :VIEW screen), and how fiddly is adding them to each project? Could a helper preload them?
  - **Time in Week 1:** how long do wiring the screen and adding the extension take? Can the kits stay wired up in their boxes between weeks?
  - The screen's **pin order**: the diagram assumes GND, VCC, SCL, SDA. Fix the diagram if ours differ.
- [ ] Order the screens and header pins in time for the course, and solder pins 19 and 20 onto every breakout (helper job).

## Other Courses
Ideas only, in [IDEAS.md](Other%20Courses/IDEAS.md).

- **Vibe Coding, Proper Development, and Vibe Coding for Proper Development:** now three separate ideas. Vibe Coding is a game each; Proper Development is no AI, changing a ready-made game by hand; the combined one is a shared class game with pull requests, branches between classes and teacher-only merge. Before planning:
  - [ ] Pick which of the three to run first.
  - [ ] Find an AI coding tool that's OK for the age group (most need accounts and are 13+), or settle on the "helper drives the AI on the big screen" format.
  - [ ] Safeguarding sign-off.
  - [ ] Pick a source control option kids can use without a command line.
  - [ ] **Timed dry run:** build the six weeks' games at home with the actual tool and model, and time each change. Most need to come back in under ~2 minutes to fit a 1-hour class (see "Will it fit in an hour?" in [IDEAS.md](Other%20Courses/IDEAS.md#vibe-coding-making-things-with-ai)).
- **8-Bit Retro Coding:** pick one machine (Spectrum or C64) when it's planned.
- [ ] Pick one or two ideas to plan properly. IDEAS.md suggests Make Music with Code and 8-Bit Retro first.
- **Concepts**, not yet courses: [Science Ninja Team Gatchaman](Other%20Courses/Science%20Ninja%20Team%20Gatchaman/CONCEPT.md) (group projects for kids the standard lessons don't grab) and [Butlerian Jihad](Other%20Courses/Butlerian%20Jihad/CONCEPT.md) (offline / mesh-network sessions).
- **Butlerian Jihad classes:** two drop-in classes for when the internet's down and class is still on, in [classes.md](Other%20Courses/Butlerian%20Jihad/classes.md). Get ready before it happens:
  - [ ] Pack the kit box, and print the page, the register, the "next time" sheet, cipher wheels and a Morse chart.
  - [ ] Ask the Club Manager to tell families class still runs when the internet's down, and to keep a printed list of emergency contacts and allergies.
  - [ ] Agree with the school: the camp stove indoors, and what happens if the building's closed.
  - [ ] Flash micro:bits with a radio messenger, and install MakeCode's offline app on the teacher's laptop.

## All courses
- **Handouts as real web pages? Not for now (decided 9 December 2026).** The short links and TV pages already run on GitHub Pages (`mtg101.github.io/CCC`), so handouts could be real web pages too: nicer looking, and they could be interactive. But Markdown on GitHub is good enough, easy to keep up by hand, and students seeing GitHub itself is a good thing. Think again if we ever need handouts that are more interactive or complex than Markdown can do.
