# Planning status
What's still to do, course by course: one line each, linking to the detail. Back to the [README](README.md).

Only future work goes here. Take things off once they're done (git history keeps the record). Detail lives on the course's own pages (its README, guide, KIT, BOM and device tests), not here.

## Focus: ready by the end of 2026
**[micro:bit 1: Blocks to Python](#microbit-1-blocks-to-python)** has to be ready to run by **31 December 2026**. Parked until then: micro:bit 2 and 3 (still taking new ideas, but no building, testing or ordering; Kuro's own robot is just for fun), everything in [Other Courses](Other%20Courses/IDEAS.md), and the concepts.

| Course | Next step |
|---|---|
| [micro:bit 1: Blocks to Python](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md) | Test what's left of Weeks 2 and 5, then Kuro's final review of each week, by 31 December |
| [micro:bit 2: Python Hackers](Microbit/2%20-%20Microbits%20-%20Python%20Hackers/README.md) | Parked. Then Kuro's review, the test kit, then order the class kit (about £383 with the test kit) |
| [micro:bit 3: Python Robotics](Microbit/3%20-%20Microbits%20-%20Python%20Robotics/README.md) | Parked. Kuro plays with his own robot (a Keyestudio car, due 22 December); then the kit questions |
| [Other Courses](Other%20Courses/IDEAS.md) | Pick one or two to plan properly |

## micro:bit 1: Blocks to Python
[Course README](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md) (short link mb-btp). Weeks 1, 3, 4 and 6 need no more testing: every piece of Python on the pages runs in the real editors every week ([the code tests](TESTS.md#microbit-code-tests)).
- [ ] **Week 2 on a real micro:bit:** the light strip in Blocks, and the fruit piano: [device tests, session 1](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/device_tests.md#session-1-at-home-with-the-kit-week-2s-strip-clips-and-fruit).
- [ ] **Week 5:** first learn the basics as a student would (Week 3's dice flipped to Python, then Week 5's Start here and the [editor](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/tutorials/w5_editor.md), [what's different](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/tutorials/w5_whats_different.md) and [when it goes wrong](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/tutorials/w5_when_it_goes_wrong.md) pages), then [device tests, session 2](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/device_tests.md#session-2-at-home-week-5-on-a-real-microbit).
- [ ] **Week 6's robot demo:** Kuro's robot follows a line and stops before a hand, in the last few minutes ([the guide's Week 6 card](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/assistant_guide.md#week-6-radio-treasure-hunt-pairs)). The demos come from [Python Robotics](#microbit-3-python-robotics).
- [ ] **Then Kuro's final review of each week, by hand**, Week 1 to 6, as a student and as an assistant.

Later:
- [ ] **Make it easy for someone else to run** (after Kuro has run it): what a new teacher would miss is in the [persona review](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/review_personas_2026-12-20.md).
- [ ] **When the DFRobot strip clips arrive** (ordered 17 December 2026): cut the strips into 10s (one each) or keep them whole (one 30-light strip per pair)? If cut, Claude changes the pages from 30 lights to 10.

## micro:bit 2: Python Hackers
[Course README](Microbit/2%20-%20Microbits%20-%20Python%20Hackers/README.md) (short links mb-hack-1 to 6) and the draft [BOM](Microbit/2%20-%20Microbits%20-%20Python%20Hackers/BOM.md) (about £383 in pairs, with the test kit).
- [ ] **Kuro reviews the course**, every week, as a student and as an assistant.
- [ ] **Buy the [test kit](Microbit/2%20-%20Microbits%20-%20Python%20Hackers/BOM.md#the-test-kit-one-of-each-first)** (one of each exact part, about £85), then work through [device tests](Microbit/2%20-%20Microbits%20-%20Python%20Hackers/device_tests.md): the drivers on real parts, every week's circuit, and the photos for the handouts. Fix the pages to match what really works.
- [ ] **Then finalise the BOM and order the kit.**
- [ ] **Idea: how sound works**, trying headphones and different speakers (USB, plain, piezo) on the micro:bit's pins. It bends the "nothing the micro:bit already has" rule; check what's safe to wire straight to a pin.
- [ ] **Idea: hacking cheap homemade sensors** (Kuro, 21 December 2026): foil door contacts and foil-and-card pressure pads; build one, then hack it. Fits Week 4.

## micro:bit 3: Python Robotics
[Course README](Microbit/3%20-%20Microbits%20-%20Python%20Robotics/README.md), [course sketch](Microbit/3%20-%20Microbits%20-%20Python%20Robotics/course_sketch.md), draft [KIT](Microbit/3%20-%20Microbits%20-%20Python%20Robotics/KIT.md) and [BOM](Microbit/3%20-%20Microbits%20-%20Python%20Robotics/BOM.md) (first pick: Maqueen Plus V3 robots with HuskyLens cameras, teams of 3, about £850). **Decided 21 December 2026:** robots only (no drones), micro:bit robots (not Pico), MicroPython on python.microbit.org with our own driver. New to robots: [the basics](Microbit/3%20-%20Microbits%20-%20Python%20Robotics/robot_basics.md).

**Now: Kuro's own robot**, a Keyestudio Smart Robot Car (KS4036F), just for fun, due 22 December 2026 ([his guide to it](Microbit/3%20-%20Microbits%20-%20Python%20Robotics/keyestudio_car.md)):
- [ ] **Build it**, with 3 AAA batteries and one of the club's micro:bits.
- [ ] **Learn to use it:** the guide, then Keyestudio's own [MakeCode tutorial](https://docs.keyestudio.com/projects/KS4036/en/latest/docs/4.MakecodeTutorial.html), then the basics page's [what to try](Microbit/3%20-%20Microbits%20-%20Python%20Robotics/robot_basics.md#playing-with-your-first-robot-what-to-try).
- [ ] **Try the [demos](Microbit/3%20-%20Microbits%20-%20Python%20Robotics/demos/README.md) and tune them** (MicroPython on python.microbit.org, with our own driver `minicar.py`; tried on a stand-in only): line follower, robot pet, radio remote, lights show. The first two are Blocks to Python's Week 6 robot demo.
- [ ] **The infrared remote in Python:** try Python Hackers' `ir.py` on pin 16.

**Later, before a class set:**
- [ ] **Buy the [test kit](Microbit/3%20-%20Microbits%20-%20Python%20Robotics/BOM.md#the-test-kit-one-of-each-first)** (one Maqueen Plus V3 with its camera and gripper, about £228; recheck prices). One robot, so no funding needed; it becomes the demo robot. It answers most of the questions below.

Questions (not before Blocks to Python is done):
- [ ] **Structured, Gatchaman teams, or a mix?** ([the sketch's two ways](Microbit/3%20-%20Microbits%20-%20Python%20Robotics/course_sketch.md#two-ways-to-run-it)). Decide after playing with Kuro's robot.
- [ ] **Which robots?** First pick the Maqueen Plus V3; fallback the Elecfreaks Smart Cutebot Pro ([choosing the robot](Microbit/3%20-%20Microbits%20-%20Python%20Robotics/BOM.md#choosing-the-robot)). Ask DFRobot or The Pi Hut how a servo and gripper fit the V3, and which socket the HuskyLens uses.
- [ ] **Which AI camera?** HuskyLens is the front-runner: what can it recognise, can students train it, and does it store any pictures?
- [ ] **Sonar and lidar:** the V3 has a laser, no ultrasonic; Kuro's Keyestudio car is the other way round (sonar, no laser). For sonar against laser: borrow Python Hackers' sensors, use the Keyestudio, or drop it.
- [ ] **AI-driven car:** can robot plus camera drive itself on a road map with printed signs? The best Week 6 mission, if so.
- [ ] **Safeguarding:** ask the Club Manager about cameras in class (no photos, recordings or stored faces of students: faces on printed pictures only).
- [ ] **Check the draft BOM:** prices, stock, the gripper, batteries and chargers; 2 more micro:bits for teams of 2?
- [ ] **Funding:** take the numbers to the Club Manager (the kit agreement covers the first two micro:bit courses, not robots). Ask about lending schemes and sponsors.
- [ ] Then decide on the class set.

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
- [ ] **Licences:** ask Tom to put his OK for the Scratch checkpoints skill in writing and pick a licence (GPL-3.0 would match). Check where these pictures came from: `Other Courses/Butlerian Jihad/chat_mesh.jpg`, `country_mesh.jpg`, `local_mesh.jpg`, `Scratch 2026-11/noits.png`, and Python Hackers' `leds_breadboard.jpg` and `.gif`.
- **Kuro reviews every course Claude helped write, before it runs:** each page as a student and as an assistant, against [learnings.md](Scratch%202026-11/learnings.md) and [CLAUDE.md](CLAUDE.md). Still to do: Blocks to Python (Week 5 for real, Week 6 a read over), Python Hackers, and each new course.
