# Planning status
Where each course's planning has got to, and what's still to do. Back to the [README](README.md).

Update this when something moves on. Tick things off rather than deleting them, so we can see what's been done.

## Focus: done by the end of 2026
These two have to be ready to run by **31 December 2026**. Everything else is on hold until they are.

1. **[Intro Scratch Course](#intro-scratch-course)**: guides, a library of 19 lessons and an example course written. Next: play the example course's tutorials on the club laptops and school WiFi, and sort a backup internet plan.
2. **[Microbit 1: MakeCode Blocks](#microbit-1-makecode-blocks)**: agree the 6-week plan, finalise the BOM, check the cupboard, then **order the kit**. Order early: Christmas post is slow.

Parked until then: Festive lights, Microbit 2, everything in [Other Courses](Other%20Courses/IDEAS.md), and the concepts.

## At a glance
| Course | Status | Next step |
|---|---|---|
| [Scratch 2026-11](Scratch%202026-11/learnings.md) | Ran in November 2026 | Done. Its [learnings](Scratch%202026-11/learnings.md) feed every other course. |
| [Intro Scratch Course](Intro%20Scratch%20Course/README.md) | Guides, 19-lesson library and example course written | Play the example course's tutorials on the club laptops |
| [Microbit 1: MakeCode Blocks](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/README.md) | Draft 6 weeks written, kit not bought | Agree the 6-week plan, then finalise the [BOM](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/BOM.md) |
| [Festive lights](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/christmas_lights.md) | Written as an at-home project | Test on a real strip, decide if it's also an in-class session |
| [Microbit 2: Blocks to Python](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/README.md) | Written | Test all the code samples |
| [Other Courses](Other%20Courses/IDEAS.md) | Ideas only | Pick one or two to plan properly |
| [Science Ninja Team Gatchaman](Science%20Ninja%20Team%20Gatchaman/CONCEPT.md) | Concept | - |
| [Butlerian Jihad](Butlerian%20Jihad/CONCEPT.md) | Concept | - |

## Intro Scratch Course
Written: [README.md](Intro%20Scratch%20Course/README.md) (start here), [teacher_guide.md](Intro%20Scratch%20Course/teacher_guide.md), [assistant_guide.md](Intro%20Scratch%20Course/assistant_guide.md), the [lesson library](Intro%20Scratch%20Course/library.md), the [example course](Intro%20Scratch%20Course/example_course.md) and [handout.md](Intro%20Scratch%20Course/handout.md) (students, example course).

Different teachers will run this, so teachers can pick any 6 lessons from the library, or use the example course.

To do:
- [x] Split the old helper guide into a teacher's guide, an assistant's guide, a lesson library and an example course.
- [ ] **Find more lessons for the library** (Russell + Claude together):
  - [x] Go through the Raspberry Pi Scratch projects (https://projects.raspberrypi.org/en/technology/scratch) against [what makes a good intro lesson](Intro%20Scratch%20Course/library.md#what-makes-a-good-intro-lesson). Shortlist the best. (December 2026: 96 projects in the catalogue, 36 shortlisted.)
  - [x] Read the shortlisted tutorials all the way through: time to first "it works", warning signs, gotchas, hidden "+" sections, mistakes in the tutorial. (December 2026: 19 lessons now in the library, the rest listed with reasons under [Checked, not in the library](Intro%20Scratch%20Course/library.md#checked-not-in-the-library).)
  - [x] Write the good ones up in the library, with Change it, Stretch, Too easy? and Watch out.
  - [x] Aim for at least 2 options for each week's idea, so teachers have a real choice. (Done. "Ask a question" is the thinnest, with 2.)
  - [ ] Look for good tutorials elsewhere (Scratch's own tutorials at https://scratch.mit.edu/ideas, and others), and recheck the Raspberry Pi catalogue for new **one screen** (`editor-`) projects.
- [x] **Make the example course great:** week 1 is now Ghostbusters (Drum Star takes 10-15 minutes before the first sound, so it's now a later-week lesson), and week 3 is the new one-screen Boat Race (the old one is retired). example_course.md and handout.md updated together.
- [x] Check the Week 5 Chatbot link still works: https://projects.raspberrypi.org/en/projects/chatbot. (Still in the Raspberry Pi catalogue, December 2026.)
- [ ] **Fix the scratch-checkpoints skill:** the Raspberry Pi API address its `fetch_course.py` uses (`learning-admin.raspberrypi.org/api/v1/en/projects/<slug>`) now returns "not found" for every project, so fetching a tutorial will fail until it's updated. The tutorial text is also on GitHub (`github.com/raspberrypilearning/<slug>`, in `en/step_N.md`), which may be a simpler source.
- [ ] **Play the example course's tutorials** on the club laptops and the school WiFi, and change **Last checked** in the library from "Dec 2026 (read)" to the month you played them.
- [ ] Sort a backup internet plan (hotspot / 5G box).

## Microbit 1: MakeCode Blocks
Written: [README.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/README.md) (helper plan), [students.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/students.md), [KIT.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/KIT.md) (what each week uses), [traffic_lights.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/traffic_lights.md), and a draft shopping list in [BOM.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/BOM.md).

To do, in this order:
- [ ] **Agree the 6-week plan.** The README has a draft. Decide whether it changes before buying anything:
  - Do breadboards / breakouts come in earlier than Week 6 (e.g. a button or LED week)?
  - Do NeoPixel strips become an in-class week?
  - One kit per student, or per pair? This roughly halves the bill.
- [ ] **Finalise the [BOM](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/BOM.md)** to match, then update KIT.md so the two agree.
- [ ] Check the cupboard: count micro:bits (V1 vs V2), battery packs, USB cables, croc clips.
- [ ] Test every USB cable is a **data** cable and label the good ones.
- [ ] Order the kit.
- [ ] Helper prep: solder headers on the breakouts (if we go with the Bit:170), pre-resistor LEDs for Week 6 Step 1, build one demo set.

## Festive lights (micro:bit NeoPixels)
Written: [christmas_lights.md](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/christmas_lights.md), an optional at-home project for students who get a micro:bit as a present.

To do:
- [ ] Test the blocks and the Python / MicroPython samples on a real WS2812 strip (V1 and V2 if we can).
- [ ] Decide if it's also an in-class session (if so, the strips in the BOM are for this).
- [ ] Mention it to students in the last class before the holidays.

## Microbit 2: Blocks to Python
Written: [README.md](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/README.md), [sessions.md](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/sessions.md), [handout.md](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/handout.md), [cheatsheet.md](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/cheatsheet.md).

To do:
- [ ] Test every code sample: the MakeCode Python ones in MakeCode (and flip each to Blocks to check it converts), the Week 6 ones in https://python.microbit.org/. Then on a real micro:bit.
- [ ] Check the cheatsheet matches what the sessions actually use.
- [ ] Runs after Microbit 1, so needs no extra kit beyond it (Week 4 stretch reuses the traffic light kit).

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

## Concepts
- [Science Ninja Team Gatchaman](Science%20Ninja%20Team%20Gatchaman/CONCEPT.md): group projects for kids the standard lessons don't grab.
- [Butlerian Jihad](Butlerian%20Jihad/CONCEPT.md): offline / mesh-network sessions.
