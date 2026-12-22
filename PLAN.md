# Planning status
What's still to do, course by course: one line each, linking to the detail. Back to the [README](README.md).

Only future work goes here. Take things off once they're done (git history keeps the record). Detail lives on the course's own pages (its README, guide, KIT, BOM and device tests), not here.

## Focus: ready by the end of 2026
**[micro:bit 1: Blocks to Python](#microbit-1-blocks-to-python)** has to be ready to run by **31 December 2026**. Parked until then: micro:bit 2, Python Hackers (still taking new ideas, but no building, testing or ordering; Kuro's own robot is for Blocks to Python's Week 6 demo), everything in [Other Courses](Other%20Courses/IDEAS.md), and the concepts.

| Course | Next step |
|---|---|
| [micro:bit 1: Blocks to Python](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md) | Test what's left of Weeks 2 and 5, then Kuro's final review of each week, by 31 December |
| [micro:bit 2: Python Hackers](Microbit/2%20-%20Microbits%20-%20Python%20Hackers/README.md) | Robots folded in (21 December 2026). Parked: then Kuro's review, the test kit, then order the class kit and the robots (about £441 with 4 robots, or about £550 with 7, a robot per pair, the test kit included) |
| [Other Courses](Other%20Courses/IDEAS.md) | Pick one or two to plan properly |

## micro:bit 1: Blocks to Python
[Course README](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md) (short link mb-btp). Weeks 1, 3, 4 and 6 need no more testing: every piece of Python on the pages runs in the real editors every week ([the code tests](TESTS.md#microbit-code-tests)).
- [ ] **Week 2 on a real micro:bit:** only the door sensors are left (the rest of Week 2 was tested on 22 December 2026): try every one when they arrive, like the LEDs: [device tests, session 1](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/device_tests.md#session-1-at-home-with-the-kit-week-2s-strip-clips-and-fruit).
- [ ] **Week 5:** first learn the basics as a student would (Week 3's dice flipped to Python, then Week 5's Start here and the [editor](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/tutorials/w5_editor.md), [what's different](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/tutorials/w5_whats_different.md) and [when it goes wrong](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/tutorials/w5_when_it_goes_wrong.md) pages), then [device tests, session 2](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/device_tests.md#session-2-at-home-week-5-on-a-real-microbit).
- [ ] **The robot, for Week 6:**
  - **What it is:** a 2-minute "what's next" show at the end of the class, after the treasure hunt. You don't teach robots.
  - **The two demos**, each on its own micro:bit:
    - [line_follower.py](Microbit/2%20-%20Microbits%20-%20Python%20Hackers/robot/line_follower.py): drives round a loop of black tape by itself;
    - [stop_before_hand.py](Microbit/2%20-%20Microbits%20-%20Python%20Hackers/robot/stop_before_hand.py): stops before your hand, like a pet.
  - **22 December 2026, when it arrives:** build it, check it, tune the two demos ([day one list](Microbit/2%20-%20Microbits%20-%20Python%20Hackers/robot/keyestudio_robot.md#day-one-when-it-arrives)).
  - **Then:** put each demo on its own labelled micro:bit.
  - **On the day:** bring the robot, both micro:bits and a loop of tape on paper; set up in a corner before class.
  - **In class:** [what to do and say](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/assistant_guide.md#the-whats-next-demo).
- [ ] **Then Kuro's final review of each week, by hand**, Week 1 to 6, as a student and as an assistant.

Later:
- [ ] **Make it easy for someone else to run** (after Kuro has run it): what a new teacher would miss is in the [persona review](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/review_personas_2026-12-20.md).
- [ ] **How students take their Python home** (Weeks 5 and 6; Kuro, 22 December 2026, for after his review of the course):
  - **Blocks (Weeks 1 to 4) is fine as it is:** MakeCode's Share QR code, or a photo of the link, as long as students and families are told how.
  - **python.microbit.org has no share links and no accounts:** projects stay in one laptop's browser, and go if it's cleared. So today it's paper.
  - **Its Save is no help:** it downloads a `.hex` (MicroPython and the code together: **Import** opens it again, but people can't read it). **Save Python script**, in the menu next to Save, gives a plain `.py`. Either way, the file is stuck on the laptop.
  - **Not USB sticks** (a security risk), and **not logging into email** on a club laptop.
  - **The idea:** a small club page on GitHub Pages: paste the code (or any text), click, and get a link and QR code with the code packed inside the link, like the Techno:bit tracker's songs.
    - **Nothing stored anywhere:** the code goes after a `#` in the link, which browsers never send to a website, so GitHub never sees it. No server, no accounts, nothing to delete.
    - **Compressed** (like a zip file) to fit: a QR code holds about 3,000 characters, so about 6,000 of code.
    - **At pickup,** a family phone scans it. The page opens on the phone with the code, a **Copy** button and **Download .py** (for python.microbit.org's **Import**). The family sends the link to their own computer from their own phone.
    - **Too long for one QR code** (the talking story?): the page splits it into "1 of 3", "2 of 3"... First try: the phone's page remembers each piece it's scanned ("2 of 3 scanned") and joins them, in the phone's browser. Fallback: each piece holds whole lines and can be pasted in order by hand. Test on a few families' phones, iPhone and Android: some camera apps open links in their own browser, which would split the pieces up.
- [ ] **When the DFRobot strip clips arrive** (ordered 17 December 2026): decide whether to cut the strips into 10s (one each) or keep them whole (one 30-light strip per pair). If cut, Claude changes the pages from 30 lights to 10.

## micro:bit 2: Python Hackers
[Course README](Microbit/2%20-%20Microbits%20-%20Python%20Hackers/README.md) (short links mb-hack-1 to 6) and the draft [BOM](Microbit/2%20-%20Microbits%20-%20Python%20Hackers/BOM.md) (about £441 in pairs with 4 robots, or about £550 with 7, a robot per pair, the test kit included).
Decided 21 December 2026: robots folded in (Weeks 3 and 4, and the hijack in Week 5), Keyestudio robots for the club (4, two pairs to each plus a spare, or 7, one per pair plus a spare: still to decide), Kuro's own for demos and as the spare. Out: the card reader, the lock-picking demo and the vault week.
- [ ] **Kuro reviews the course**, every week, as a student and as an assistant.
- [ ] **Buy the [test kit](Microbit/2%20-%20Microbits%20-%20Python%20Hackers/BOM.md#the-test-kit-one-of-each-first)** (one of each exact part, about £57: one of the 7 kits, bought first; the robot weeks are tried on Kuro's robot), then work through [device tests](Microbit/2%20-%20Microbits%20-%20Python%20Hackers/device_tests.md): the drivers on real parts, every week's circuit, and the photos for the handouts. Fix the pages to match what really works.
- [ ] **Decide how many robots:** a robot per two pairs (4 with a spare, about £441 in all) or a robot per pair (7 with a spare, about £550 in all). Both are costed in the [BOM](Microbit/2%20-%20Microbits%20-%20Python%20Hackers/BOM.md#at-a-glance-what-it-costs).
- [ ] **Then finalise the BOM and order the kit.**
- [ ] **Idea: how sound works**, trying headphones and different speakers (USB, plain, piezo) on the micro:bit's pins. It bends the "nothing the micro:bit already has" rule; check what's safe to wire straight to a pin.
- [ ] **Idea: hacking cheap homemade sensors** (Kuro, 21 December 2026): foil door contacts and foil-and-card pressure pads; build one, then hack it. Fits Week 6.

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
