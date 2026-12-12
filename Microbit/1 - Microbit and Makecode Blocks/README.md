# Intro to micro:bit with MakeCode Blocks
A 6-week course where students make a tiny real computer do what they tell it: pictures on the LED screen, buttons, shaking and tilting, light and temperature sensors, sound, radio messages to each other, and finally clipping a strip of colour-changing lights to the micro:bit and making them dance.

- Student page (share this one): [students.md](students.md)
- Each week's handout: [1: Hello micro:bit](week_1.md) · [2: Shake it, tilt it](week_2.md) · [3: Sensors](week_3.md) · [4: Make some noise](week_4.md) · [5: Radio](week_5.md) · [6: Wire Up Real Lights, or Game Arcade](week_6.md) (which points to [with the kit](week_6_kit.md) or [without](week_6_nokit.md)). Short links mtg101.github.io/CCC/mb1-1 to mb1-6, plus mb1-6-kit and mb1-6-nokit, and add `/tv` for the classroom TV (see [SHORT_LINKS.md](../../SHORT_LINKS.md)).
- Kit list: [KIT.md](KIT.md) · Shopping list (draft): [BOM.md](BOM.md)
- Planning status and to-dos: [PLAN.md](../../PLAN.md)
- Week 6 guide: [christmas_lights.md](christmas_lights.md) (light strips on crocodile clips), plus traffic lights on the strip (on [week_6_kit.md](week_6_kit.md#traffic-lights-on-the-strip)). The breadboard traffic lights have moved to [micro:bit Inventors](../3%20-%20Microbit%20Inventors/README.md).
- Wiring diagrams: [diagrams/](diagrams/), drawn by [../tools/draw_wiring.py](../tools/draw_wiring.py), shared by the micro:bit courses (change a circuit in the script, then run `python Microbit/tools/draw_wiring.py` from the top folder)
- The tree lights page is also an at-home project, for students who get a micro:bit as a present
- MakeCode: https://makecode.microbit.org/
- Quick top link: https://github.com/mtg101/CCC

This page is for us helpers. It's built on the lessons in [Scratch 2026-11/learnings.md](../../Scratch%202026-11/learnings.md):
- **Fast feedback**: something on the micro:bit lights up, moves or beeps within 5 minutes of sitting down. Every week.
- **Understand it, get creative**: every week has "change it" questions about the *code*, not just which picture to show.
- **Works for every level**: a quick win everyone can do, then a menu of tutorials from easy to hard, then build-your-own challenges.
- **Trickle-in friendly**: students arrive over the first 10 minutes or more, so there's no big intro and no waiting for everyone. A 30-second welcome, and the quick win is on the student page so late arrivals can start without us.
- **One template, not six scripts**: every class runs the same way. Only the tutorials change.
- **No show and tell to the class**: students show their family at pickup instead. Showing the class leaves students who are behind feeling bad.
- **Everyone is "they"**, and it's "show your family", not "show your parents" (see [A note on words](#a-note-on-words)).

## Why micro:bit?
The students already know blocks from Scratch, and a few will have met the micro:bit in Class 5 of the November course. MakeCode blocks look and feel like Scratch, but the code runs on a real device you can hold, shake, wire up and carry across the room. That's instant "I made a thing" magic.

MakeCode also lets you flip any project between **Blocks**, **Python** and **JavaScript**. We don't teach text code in this course, and we keep Python out of the way until near the end, so it doesn't distract from learning blocks. At the end of Week 5 (radio), students get a 1-minute "peek at the Python" of their own project, as a preview of the follow-on course (micro:bit Blocks to Python), so it feels like a small step, not a cliff. Not in Week 6: wiring up real lights is plenty of new for one class, and the Python would get lost.

# The class template (every week)

| Time | What | Notes |
|---|---|---|
| As each student arrives | **Welcome + quick win** | "Hi, grab a seat and a micro:bit, open the student page, start with this week's quick win. Shout if you get stuck." 30 seconds, max. No big intro and no waiting for everyone: late arrivals do exactly the same, whenever they get here. |
| First 10 minutes for each student | **Everyone gets a win** | Helpers go round making sure each student gets the quick win working, first in the simulator, then on a real micro:bit. Ask the "change it" questions one to one. Spot students who find it too easy and point them at the harder end of the menu. |
| Most of the hour | **Pick a tutorial** | Students choose from the week's menu, easiest first. Helpers circulate asking "what could you change?" whenever someone finishes a tutorial. Most are MakeCode's own step-by-step tutorials. The ones marked *(page)* are projects on microbit.org (the micro:bit Educational Foundation's site): students read the page and build it in a new project, and only press **Open in MakeCode** to see the finished code if they're stuck. |
| Last 5 minutes | **Show your family** | Encourage students to show their family what they made at pickup. No show and tell to the class. (In Week 5 only, this is also when they hear what's next: a peek at the Python, and real lights next week.) |

## Every week: the "change it" questions
When a student says "I'm done", don't hand them the next tutorial straight away. Ask one of these first:
- What happens if you change *that number*? Try it, then guess before you download.
- Can you make it happen on a *different* button / shake / tilt?
- Can you make it do it *twice*? *Forever*? Only *sometimes*?
- What would you need to add to make it a *game*? A score? A timer?

## Helping in class
The [Assistant's guide](../../Intro%20Scratch%20Course/assistant_guide.md) for the Intro Scratch Course works here too, apart from the Scratch bugs. The short version:
- **Let them drive.** Keep your hands off their mouse. Point and ask questions.
- **Ask what they're trying to do, and what isn't working.** Teach them to ask for help the same way.
- **Watch for the quiet ones.** Some students work silently and never ask. Go over, ask what they're making, and ask the "change it" questions once it works.
- **Can't fix it?** Ask another helper, then the teacher. No shame in either.

## Arriving late or missing a week
- **Every week stands alone.** Nobody needs last week's project, so a missed week doesn't matter.
- **Late?** Same welcome, same quick win, from the student page. Don't hold anyone back to catch them up.
- **Radio week (Week 5):** a latecomer joins the nearest table's radio group, or uses a helper's micro:bit as their partner.
- **Pairs week (Week 6):** a latecomer joins a pair as a three, or pairs with another latecomer.

## Downloading to the micro:bit (the bit that goes wrong)
1. Plug the micro:bit into the laptop with the USB cable.
2. **The first time** (and after swapping laptop or micro:bit), click **Download** in Chrome or Edge: MakeCode asks to pair, then the browser lists the micro:bit: pick it and click **Connect**. **After that**, **Download** sends straight to the micro:bit. If the pairing doesn't start, click the **...** next to **Download** and choose **Connect device**. The whole thing step by step, with screenshots: [connecting.md](../connecting.md).
3. If that doesn't work: click **Download**, then drag the `.hex` file onto the **MICROBIT** drive.

Everyone should try their code in the **simulator** on the left first. It's faster than downloading, and it's how students without a micro:bit can carry on at home.

### "It's not working" checklist
- Laptop battery running out? Plug it into one of the club's USB-C chargers (see [Before each class](#before-each-class)).
- Did they actually download the latest version? (The simulator updates by itself; the real micro:bit doesn't.)
- Is the USB cable a *data* cable? Charge-only cables are the #1 time-waster. Swap it.
- Battery pack switched on, batteries not flat?
- Radio weeks: is everyone in the group on the **same radio group number**, and nobody else on it?
- Week 6: is the clip on the strip's **DIN** end (the arrows point away from it)? Is its GND clipped to the micro:bit's **GND**? Nothing lights: check the brightness isn't 0, then the clips.
- Can't see all of MakeCode? The school's touchscreen laptops have tiny screens, so a tutorial's full instructions (at the top) need scrolling to see. Show them how, or zoom the browser out (**Ctrl** and **-**; **Ctrl** and **0** puts it back), or press **F11** for full screen. (Not yet tried on the school's laptops: check it helps.)
- micro:bit V1 or V2? Sound, microphone and touch-logo tutorials need a V2 (see [KIT.md](KIT.md)).

## Before the course
- **At most 12 students in a class** (safeguarding rules). The kit is planned for 12, plus 2 spare micro:bits (see [KIT.md](KIT.md)).
- **Ask the Club Manager to send families the [student page](students.md) link.** Only the Club Manager contacts families (safeguarding rules), so don't email them yourself. Ask them to mention that students don't need their own micro:bit: everything works in the simulator at home, with no account needed.
- Click through every week's links on the club laptops. MakeCode sometimes renames or moves tutorials.
- Brief the helpers: send them this page and the student page.

## Before each class
Set up the laptops before students arrive. They're the school's, and live in the charging trolley, which can't come to the tables, so a laptop that runs out in class can't go back in.
1. **Check each laptop's battery.** If one is low, leave it in the trolley to charge and take another.
2. **Log in** and open this week's page in Chrome or Edge.
3. **Put the club's USB-C laptop chargers out** (once we have them: see [CUPBOARD.md](../../CUPBOARD.md#to-buy-for-the-club)), ready for any laptop that runs low during class.

# The six weeks
Each week's handout has its quick win, tutorial menu, "change it" ideas and challenges, so students (and helpers) work from that. This page only has what helpers need on top.

| Week | Title | Big idea | Quick win |
|---|---|---|---|
| [1](week_1.md) | [Hello micro:bit](week_1.md) | Code makes a real thing do what you say | Flashing Heart, then download it to a real micro:bit |
| [2](week_2.md) | [Shake it, tilt it](week_2.md) | The micro:bit feels movement; random numbers make games | Dice: shake to roll |
| [3](week_3.md) | [Sensors](week_3.md) | It measures the world, and **if** blocks decide what to do | Temperature on A, light level on B |
| [4](week_4.md) | [Make some noise](week_4.md) | Sound is numbers too: notes, beats, lengths | A melody on A, another on B |
| [5](week_5.md) | [Radio](week_5.md) | micro:bits talk without wires; the group number decides who listens | Send "hi" to a partner |
| [6](week_6.md) | [Wire Up Real Lights](week_6_kit.md), or the [Game Arcade](week_6_nokit.md) | The pins let code control things outside the micro:bit | The whole light strip red |

## Week by week, for helpers
- **Week 1:** everything is new, so as each student arrives, a helper sits with them on the Flashing Heart (one to one, not a demo to the room). Show, then let them drive: MakeCode's layout (instructions at the top, blocks in the middle, code on the right: like Scratch), the **simulator** on the left (click its A and B), then **downloading** (see [above](#downloading-to-the-microbit-the-bit-that-goes-wrong)), then the battery pack, so it works unplugged. That loop is the whole course: **build it, try it in the simulator, download it, try it for real.** Get every student to download *something* today, even if it's just the heart.
- **Week 2:** battery packs on, so things can be shaken. Students who did Dice in the November course can go straight to the menu. Variables appear for the first time (Step Counter, Rock Paper Scissors): ask "what's stored in that box, and when does it change?"
- **Week 3:** the temperature sensor reads the *chip's* temperature, so it's a couple of degrees off, and holding it warms it up: a good conversation, not a problem. Put a couple of fridge magnets in the kit box for the Magic Button Trick.
- **Week 4:** 15 micro:bits beeping at once is loud: agree a "hands off, silence" signal at the start. V1 micro:bits need headphones or a buzzer on pin 0 (see [KIT.md](KIT.md)); no headphones, and students play their tunes in the simulator, through the laptop's speakers. For the music fans, finish with [Techno:bit](https://github.com/mtg101/Techno-bit).
- **Week 5:** give each table a radio group number on a sticky note first. Messages going missing, or strangers' messages appearing, is always the group number. Finish with a whole-class game: one helper micro:bit sends "now!" and everyone's reacts. **Last 5 minutes, to each student or table:** click the **Python** tab on their radio project ("same program, written as text: that's our next course", a preview of [micro:bit Blocks to Python](../2%20-%20Microbit%20Blocks%20to%20Python/README.md)), and "next week your micro:bit controls a strip of real lights".
- **Week 6, with the light strips** ([week_6_kit.md](week_6_kit.md), short link mb1-6-kit): as each pair sits down, show them the strip piece and the three clips: **pin 0** to the strip's **DIN**, **3V** to its **5V**, **GND** to its **GND**, on the end the arrows point away from (as in [christmas_lights.md](christmas_lights.md#a-short-piece-up-to-about-10-lights-power-from-the-microbit)). Students work in pairs. Keep the brightness at 40 or less (the micro:bit powers it), and whole-strip flashes slower than about 3 a second (see the safety notes in christmas_lights.md). A micro:bit that keeps restarting when the lights come on: fewer lights, or lower brightness. Leave the lights running at the end for families at pickup, and mention christmas_lights.md to anyone getting a micro:bit as a present. Why strips, not breadboards: three crocodile clips cost about £45 for the class, against about £190 with breadboards, which wait for [micro:bit Inventors](../3%20-%20Microbit%20Inventors/README.md).
- **Week 6, no strips** ([week_6_nokit.md](week_6_nokit.md), short link mb1-6-nokit): if the strips haven't arrived, aren't enough to go round, or go missing, run the **Game Arcade** instead, and put that page's TV version up. Not a watered-down light show: games made from everything in Weeks 1 to 5, where variables and loops earn their keep. When a student finishes a tutorial, ask "what makes it harder?" and "where's the score kept?"

# A note on words
Two small habits that save awkward moments (the same as in the [Intro Scratch Course](../../Intro%20Scratch%20Course/teacher_guide.md#a-note-on-words)):
- **Say "they" when talking about a student**, or just use their name. It's easy to guess wrong from hair or clothes, and "they" is never wrong.
- **Say "your family" rather than "your mum and dad"** or "your parents". Students get picked up by grandparents, one parent, carers, older brothers and sisters, or live in two homes. "Your family" fits all of them.

These are habits, not rules to get told off about. If "ask your mum" slips out, don't worry, just carry on.

# After this course
- **Two follow-on courses**, one language per class:
  - **[micro:bit Blocks to Python](../2%20-%20Microbit%20Blocks%20to%20Python/README.md)**: the same kinds of projects, but students flip from Blocks to Python in MakeCode and slowly start typing instead of dragging. The "peek at the Python" at the end of Week 5 is a preview of that.
  - **[micro:bit Inventors](../3%20-%20Microbit%20Inventors/README.md)**: real circuits on a breadboard, still in Blocks. Week 6's light strips are its taster.
- Students who want their own micro:bit: links on the [student page](students.md#want-to-keep-going-at-home). They can carry on in the simulator for free without one.
- Students getting a micro:bit for Christmas (or another winter celebration): point them at [christmas_lights.md](christmas_lights.md): they'll have started it in Week 6. It builds on Weeks 3, 5 and 6 (sensors, radio, wiring), works in the simulator without a strip, and flips to Python as a taster for the follow-on course. Worth a mention in the last week before the holidays.
