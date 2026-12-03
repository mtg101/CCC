# Planning status
Where each course's planning has got to, and what's still to do. Back to the [README](README.md).

Update this when something moves on. Tick things off rather than deleting them, so we can see what's been done.

## Focus: done by the end of 2026
These two have to be ready to run by **31 December 2026**. Everything else is on hold until they are.

1. **[Generic Scratch](#generic-scratch)** (the intro Scratch course): written, so it's mostly checking. Test the Chatbot link, click through all 6 tutorials on the club laptops and school WiFi, and sort a backup internet plan.
2. **[Microbit 1: MakeCode Blocks](#microbit-1-makecode-blocks)**: agree the 6-week plan, finalise the BOM, check the cupboard, then **order the kit**. Order early: Christmas post is slow.

Parked until then: Festive lights, Microbit 2, everything in [Other Courses](Other%20Courses/IDEAS.md), and the concepts.

## At a glance
| Course | Status | Next step |
|---|---|---|
| [2026-11 Scratch](2026-11/learnings.md) | Ran in November 2026 | Done. Its [learnings](2026-11/learnings.md) feed every other course. |
| [Generic Scratch](Generic%20Scratch/CONCEPT.md) | Written, ready to run | Click through all 6 tutorials (Chatbot link especially) |
| [Microbit 1: MakeCode Blocks](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/README.md) | Draft 6 weeks written, kit not bought | Agree the 6-week plan, then finalise the [BOM](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/BOM.md) |
| [Festive lights](Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/christmas_lights.md) | Written as an at-home project | Test on a real strip, decide if it's also an in-class session |
| [Microbit 2: Blocks to Python](Microbit/2%20-%20Microbit%20Blocks%20to%20Python/README.md) | Written | Test all the code samples |
| [Other Courses](Other%20Courses/IDEAS.md) | Ideas only | Pick one or two to plan properly |
| [Science Ninja Team Gatchaman](Science%20Ninja%20Team%20Gatchaman/CONCEPT.md) | Concept | - |
| [Butlerian Jihad](Butlerian%20Jihad/CONCEPT.md) | Concept | - |

## Generic Scratch
Written: [CONCEPT.md](Generic%20Scratch/CONCEPT.md), [lessons.md](Generic%20Scratch/lessons.md) (helper guide) and [handout.md](Generic%20Scratch/handout.md) (students).

To do:
- [ ] Check the Week 5 Chatbot link still works: https://projects.raspberrypi.org/en/projects/chatbot. If it's moved or gone, swap in something with the same idea and update both lessons.md and handout.md.
- [ ] Click through all 6 tutorials on the club laptops and the school WiFi (see "Before the course" in lessons.md).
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
