# Intro to micro:bit with MakeCode Blocks
A 6-week course where students make a tiny real computer do what they tell it: pictures on the LED screen, buttons, shaking and tilting, light and temperature sensors, sound, radio messages to each other, and finally wiring up their own traffic lights and a strip of colour-changing Christmas lights on a breadboard.

- Student page (share this one): [students.md](students.md)
- Each week's handout: [1](week_1.md) · [2](week_2.md) · [3](week_3.md) · [4](week_4.md) · [5](week_5.md) · [6](week_6.md) (which points to [with the kit](week_6_kit.md) or [without](week_6_nokit.md)). Short links mtg101.github.io/CCC/mb1-1 to mb1-6, plus mb1-6-kit and mb1-6-nokit, and add `/tv` for the classroom TV (see [SHORT_LINKS.md](../../SHORT_LINKS.md)).
- Kit list: [KIT.md](KIT.md) · Shopping list (draft): [BOM.md](BOM.md)
- Planning status and to-dos: [PLAN.md](../../PLAN.md)
- Week 6 guides: [traffic_lights.md](traffic_lights.md), then [christmas_lights.md](christmas_lights.md)
- Wiring diagrams: [diagrams/](diagrams/), drawn by [tools/draw_wiring.py](tools/draw_wiring.py) (change a circuit in the script, then run `python tools/draw_wiring.py`)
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

MakeCode also lets you flip any project between **Blocks**, **Python** and **JavaScript**. We don't teach text code in this course, and we keep Python out of the way until near the end, so it doesn't distract from learning blocks. At the end of Week 5 (radio), students get a 1-minute "peek at the Python" of their own project, as a preview of the follow-on course (Microbit Blocks to Python), so it feels like a small step, not a cliff. Not in Week 6: wiring up real lights is plenty of new for one class, and the Python would get lost.

# The class template (every week)

| Time | What | Notes |
|---|---|---|
| As each student arrives | **Welcome + quick win** | "Hi, grab a seat and a micro:bit, open the student page, start with this week's quick win. Shout if you get stuck." 30 seconds, max. No big intro and no waiting for everyone: late arrivals do exactly the same, whenever they get here. |
| First 10 minutes for each student | **Everyone gets a win** | Helpers go round making sure each student gets the quick win working, first in the simulator, then on a real micro:bit. Ask the "change it" questions one to one. Spot students who find it too easy and point them at the harder end of the menu. |
| Most of the hour | **Pick a tutorial** | Students choose from the week's menu, easiest first. Helpers circulate asking "what could you change?" whenever someone finishes a tutorial. |
| Last 5 minutes | **Show your family** | Encourage students to show their family what they made at pickup. No show and tell to the class. (In Week 5 only, this is also when they hear what's next: a peek at the Python, and breadboards next week.) |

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
2. In MakeCode, click the **...** next to **Download** and choose **Connect device** (Chrome or Edge). After that, **Download** sends straight to the micro:bit.
3. If that doesn't work: click **Download**, then drag the `.hex` file onto the **MICROBIT** drive.

Everyone should try their code in the **simulator** on the left first. It's faster than downloading, and it's how students without a micro:bit can carry on at home.

### "It's not working" checklist
- Did they actually download the latest version? (The simulator updates by itself; the real micro:bit doesn't.)
- Is the USB cable a *data* cable? Charge-only cables are the #1 time-waster. Swap it.
- Battery pack switched on, batteries not flat?
- Radio weeks: is everyone in the group on the **same radio group number**, and nobody else on it?
- Week 6: is the LED the right way round (long leg towards the pin)? Is the black lead on **GND**?
- micro:bit V1 or V2? Sound, microphone and touch-logo tutorials need a V2 (see [KIT.md](KIT.md)).

## Before the course
- **Ask the Club Manager to send families the [student page](students.md) link.** Only the Club Manager contacts families (safeguarding rules), so don't email them yourself. Ask them to mention that students don't need their own micro:bit: everything works in the simulator at home, with no account needed.
- Click through every week's links on the club laptops. MakeCode sometimes renames or moves tutorials.
- Brief the helpers: send them this page and the student page.

# The six weeks

## Week 1: Hello micro:bit (LED screen + buttons)
**Big idea:** code makes a real thing do what you say, and you're in charge of when.

**First: MakeCode, the simulator, and downloading.** This week everything is new, so as each student arrives, a helper sits with them and walks them through it on the Flashing Heart (one to one, not a demo to the room, because students trickle in). Show, then let them drive:
1. **MakeCode:** open the Flashing Heart link. The instructions are at the top (click **Next** to go on); in the middle are the block categories (Basic, Input, Music...); on the right is where you build your code. Same idea as Scratch: find a block, drag it in.
2. **The simulator:** the micro:bit picture on the left. It's a pretend micro:bit that runs your code straight away, every time you change it. Click its **A** and **B** buttons with the mouse. Always try it here first: it's the quickest way to see if it works.
3. **Download to a real micro:bit:**
   - Plug the micro:bit into the laptop with the USB cable.
   - The first time: click the **...** next to **Download**, choose **Connect device**, follow the steps and pick the micro:bit in the pop-up. After that, **Download** sends straight to the micro:bit.
   - Watch the light on the back flash while it copies. Then the heart is on the real micro:bit!
   - Plug in the battery pack, unplug the USB cable, and it still works. It's a real computer on its own.
   - Changed the code? Download again. The simulator updates by itself; the real micro:bit doesn't.
   - If Connect device won't work, see [Downloading to the micro:bit](#downloading-to-the-microbit-the-bit-that-goes-wrong).

That loop is the whole course: **build it, try it in the simulator, download it, try it for real.** Every student should do it at least once today.

- **Quick win:** [Flashing Heart](https://makecode.microbit.org/#tutorial:/projects/flashing-heart). Try it in the simulator, then download it to a real micro:bit.
- **Tutorial menu:**
  - [Name Tag](https://makecode.microbit.org/#tutorial:/projects/name-tag): scroll your name
  - [Smiley Buttons](https://makecode.microbit.org/#tutorial:/projects/smiley-buttons): different faces on A, B and A+B
  - [Tug-of-LED](https://makecode.microbit.org/#tutorial:/projects/tug-of-led): a two-player button game
  - [7 Seconds](https://makecode.microbit.org/#tutorial:/projects/7-seconds) (harder: press a button after *exactly* 7 seconds)
  - [Snap the Dot](https://makecode.microbit.org/#tutorial:/projects/snap-the-dot) (harder: a timing game with a moving dot)
- **Change it:** make the heart beat faster. Draw your *own* picture with **show leds**. Make button B show something only *you* would think of.
- **Build your own:** a 3-frame animation (a waving stick person? a blinking eye?) that plays when you press A.
- **Helper notes:** this is the week to sort out downloading. Get every student to download *something* to a real micro:bit, even if it's just the heart.

## Week 2: Shake it, tilt it (accelerometer + random)
**Big idea:** the micro:bit can feel movement, and random numbers make games fun.

- **Quick win:** [Dice](https://makecode.microbit.org/#tutorial:/projects/dice). Shake to roll. Battery packs on, so it can be shaken properly!
- **Tutorial menu:**
  - [Coin Flipper](https://makecode.microbit.org/#tutorial:/projects/coin-flipper)
  - [Level](https://makecode.microbit.org/#tutorial:/projects/level): is the table flat?
  - [Step Counter](https://makecode.microbit.org/#tutorial:/projects/step-counter)
  - [Rock Paper Scissors](https://makecode.microbit.org/#tutorial:/projects/rock-paper-scissors)
  - [Rock Paper Scissors V2](https://makecode.microbit.org/#tutorial:/projects/rock-paper-scissors-v2): the same game with sound effects
  - [Heads Guess!](https://makecode.microbit.org/#tutorial:/projects/heads-guess) (harder: uses tilt and a word list)
- **Change it:** make a 12-sided dice. Make the dice show dots instead of numbers. Make rock-paper-scissors-lizard-Spock.
- **Build your own:** a "magic 8-ball" that shows a random answer (Yes / No / Ask again) when shaken.
- **Helper notes:** students who did Dice in the November course can go straight to the menu. Variables appear here for the first time (Step Counter, Rock Paper Scissors): ask "what's stored in that box, and when does it change?"

## Week 3: Sensors (light, temperature, compass, touch)
**Big idea:** the micro:bit can measure the world, and **if** blocks let it decide what to do about it.

- **Quick win (build it, no tutorial):** two blocks. **on button A pressed** → **show number (temperature)**. Then do the same on B with **light level**. Cover the screen with your hand and press B again.
- **Tutorial menu:**
  - [Light Level Meter](https://makecode.microbit.org/#tutorial:/projects/light-level-meter): a bar graph of how bright it is
  - [Love Meter](https://makecode.microbit.org/#tutorial:/projects/love-meter): touch the pins
  - [Compass](https://makecode.microbit.org/#tutorial:/projects/compass)
  - [Clap Lights](https://makecode.microbit.org/#tutorial:/projects/v2-clap-lights): uses the microphone (V2 only)
  - [Blow Away](https://makecode.microbit.org/#tutorial:/projects/v2-blow-away): blow on the microphone to scare off a ghost (V2)
  - [Magic Button Trick](https://makecode.microbit.org/#tutorial:/projects/magic-button-trick): uses the compass sensor and a magnet (put a couple of fridge magnets in the kit box)
  - [Cat Napping](https://makecode.microbit.org/#tutorial:/projects/v2-cat-napping) (harder: logs light levels to find a sunny spot, V2)
- **Change it:** turn the light-level number into a night light: **if** it's dark, show a sun, **else** clear the screen. What number counts as "dark"? Test it!
- **Build your own:** a "too hot / too cold / just right" thermometer, or a burglar alarm that goes off when someone opens a dark drawer or box.
- **Helper notes:** the temperature sensor reads the *chip* temperature, so it's a couple of degrees off. That's a good conversation, not a problem. Holding it warms it up.

## Week 4: Make some noise (speaker + music)
**Big idea:** sound is just numbers too: notes, beats and how long they last.

- **Quick win (build it, no tutorial):** **on button A pressed** → **play melody** (pick one). Then make B play a *different* one.
- **Tutorial menu:**
  - [Pet Hamster](https://makecode.microbit.org/#tutorial:/projects/v2-pet-hamster): a pet that reacts to you (V2)
  - [Countdown](https://makecode.microbit.org/#tutorial:/projects/v2-countdown) (V2)
  - [Dance to the Beat](https://makecode.microbit.org/#tutorial:/projects/v2-play-sound): tilt the micro:bit to change the beat (V2)
  - [Clap Lights](https://makecode.microbit.org/#tutorial:/projects/v2-clap-lights), if they didn't do it last week (V2)
- **Change it:** write your own tune with **play tone** blocks. Play the start of a song everyone knows and see if a friend can guess it.
- **Build your own:** a light theremin. In a **forever** loop, play a tone where the pitch comes from **light level** (try multiplying it by 4). Wave your hand over it. Or use tilt for pitch instead!
- **Helper notes:** 15 micro:bits beeping at once is loud. Agree a "hands off, silence" signal at the start of class. V1 micro:bits need headphones or a buzzer on pin 0 for sound (see [KIT.md](KIT.md)). **No headphones?** Students play their tunes in the MakeCode simulator instead: it plays through the laptop's speakers. For the music fans: [Techno:bit](https://github.com/mtg101/Techno-bit) is the demo to finish on.

## Week 5: Radio (talk to each other)
**Big idea:** micro:bits can send messages to each other without wires, and the *group number* decides who's listening.

- **First, set up groups:** each table gets a radio group number on a sticky note (1, 2, 3...). Nobody uses a number that isn't theirs.
- **Quick win (build it, no tutorial):** **on start** → **radio set group** (your number). **On button A pressed** → **radio send string "hi"**. **On radio received string** → **show string**. Download to two micro:bits and press A.
- **Tutorial menu:**
  - [Mood Radio](https://makecode.microbit.org/projects/mood-radio): send a happy or sad face to a friend (a step-by-step page rather than a tutorial: build it in a new project)
  - [Micro Chat](https://makecode.microbit.org/#tutorial:/projects/micro-chat)
  - [Hot Potato](https://makecode.microbit.org/#tutorial:/projects/hot-potato): a game for a group
  - [Morse Chat](https://makecode.microbit.org/#tutorial:/projects/v2-morse-chat): send Morse code (V2)
- **Change it:** send a *picture* instead of words (send a number, and the receiver chooses a picture for each number). Make it beep when a message arrives.
- **Build your own:** a class voting machine. Everyone presses A for yes or B for no, and one "counter" micro:bit adds up the votes.
- **Helper notes:** if messages go missing or strangers' messages appear, it's always the group number. Finish with a whole-class game: one helper micro:bit sends "now!" and everyone's micro:bit reacts.
- **Last 5 minutes: what's next (this week only).** Two teasers, to each student or table:
  - **Peek at the Python:** get them to click the **Python** tab on their own radio project: "Same program, written as text. That's our next course." No explanation needed. It's a preview of [Microbit Blocks to Python](../2%20-%20Microbit%20Blocks%20to%20Python/README.md).
  - **Next week, wires:** "Next week your micro:bit plugs into a breadboard and controls real lights."

## Week 6: Traffic lights and tree lights (breadboard, LEDs and a light strip)
**Big idea:** the pins let code control things *outside* the micro:bit. This is how robots, lights and gadgets work.

- **Getting started:** the top of [traffic_lights.md](traffic_lights.md) explains the pins, the breakout, how a breadboard's holes are joined, and that a circuit is a loop. Students trickle in, so go through it with each pair as they sit down (two minutes, with the real board in front of them), not as a talk to the room.
- **What it really looks like:** the diagrams are tidy, but a real breadboard soon isn't. This is a test board with LEDs, a button and a NeoPixel strip on the 5609, all working (there's also the [video with sound](leds_breadboard.mp4) and a [sharper photo](leds_breadboard.jpg)). Worth showing students, so a tangle of wires doesn't feel like they've done it wrong. What matters is that each wire goes to the right hole.

  <a href="leds_breadboard.mp4"><img src="leds_breadboard.gif" alt="A real Kitronik 5609 board running: the micro:bit in the breakout, a breadboard with blinking LEDs, resistors and a button, a tangle of coloured jumper wires, and a NeoPixel strip glowing red across the desk." width="240"></a>

- **Quick win:** blink one LED on the breadboard. Follow Step 1 of [traffic_lights.md](traffic_lights.md): one LED, one resistor and two wires, so it works in a few minutes.
- **Main build:** red, yellow and green LEDs running the real UK traffic light sequence (red, red+amber, green, amber, red). Steps 2 and 3 of [traffic_lights.md](traffic_lights.md).
- **Then the tree lights:** when a pair's traffic lights run, give them a short piece of NeoPixel strip to connect with crocodile clips: light it up, then a rainbow chase (Steps 1 and 2 of [christmas_lights.md](christmas_lights.md); the in-class wiring is still to be written, once a strip has been tested). Every light on the strip can be any colour, from one pin. The other patterns, buttons and shake are stretch, or for at home.
- **Change it:** make the green light last longer. What's the UK sequence vs the one in other countries?
- **Build your own (stretch):**
  - A pedestrian crossing: press A to cross, the lights change, a beep plays and a walking person shows on the screen.
  - More pins: move the lights to pins 8, 12 and 16 on the breakout, or add a second set (Step 4).
  - Radio traffic lights: one micro:bit is the "control room" and changes another table's lights by radio (Week 5 + Week 6!).
- **No kit?** If the breadboard kit hasn't arrived, isn't enough to go round, or goes missing, run the [Game Arcade](#week-6-backup-game-arcade-no-kit-needed) instead: a different lesson that needs only laptops, micro:bits and cables. Students open [week_6_nokit.md](week_6_nokit.md) (short link mb1-6-nokit) instead of [week_6_kit.md](week_6_kit.md) (mb1-6-kit), so put that one's TV page up.
- **Helper notes:** it's a full hour, so keep the traffic lights to Steps 1 to 3 before the strip, and save their stretch challenges for pairs who finish the strip. Pairs who don't reach the strip can do it in the simulator at home. Students work in pairs this week to share kit. Put LEDs and resistors in small pots per pair so nothing ends up on the floor. Families picking up love a room full of blinking traffic lights, so leave them running at the end.

## Week 6 backup: Game Arcade (no kit needed)
For when the breadboard kit isn't there. Not a watered-down traffic lights: a different lesson, and a good finale in its own right.

**Big idea:** everything from Weeks 1 to 5 (the screen, buttons, shaking, sensors, sound and radio) is enough to make real games. Games are where variables and loops really earn their keep.

- **Quick win (build it, no tutorial):** a button-bashing game. **on start** → **set score to 0**. **on button A pressed** → **change score by 1** → **show number score**. **on shake** → **set score to 0**. How high can you get in 10 seconds while a friend counts?
- **Tutorial menu:**
  - [Tug-of-LED](https://makecode.microbit.org/#tutorial:/projects/tug-of-led): two players, one micro:bit
  - [Hot Potato](https://makecode.microbit.org/#tutorial:/projects/hot-potato), if they didn't do it in Week 5
  - [7 Seconds](https://makecode.microbit.org/#tutorial:/projects/7-seconds): press a button after *exactly* 7 seconds
  - [Snap the Dot](https://makecode.microbit.org/#tutorial:/projects/snap-the-dot): a timing game with a moving dot
  - [Crashy Bird](https://makecode.microbit.org/#tutorial:/projects/crashy-bird) (harder: a whole game, with obstacles flying at you)
- **Change it:** make the game get faster the longer you play. Add a sound when you win, and a different one when you lose. Show a high score.
- **Build your own:** invent a game that uses a sensor or the radio. A two-player radio reaction duel (who presses first after "GO!"?). A "don't wake the hamster" game where any noise loses (the microphone). A maze you steer by tilting.
- **Helper notes:** students who finish a tutorial: "what makes it harder?" and "where's the score kept?" are the questions. Games are easy to show off at pickup, so encourage everyone to show their family.

# A note on words
Two small habits that save awkward moments (the same as in the [Intro Scratch Course](../../Intro%20Scratch%20Course/teacher_guide.md#a-note-on-words)):
- **Say "they" when talking about a student**, or just use their name. It's easy to guess wrong from hair or clothes, and "they" is never wrong.
- **Say "your family" rather than "your mum and dad"** or "your parents". Students get picked up by grandparents, one parent, carers, older brothers and sisters, or live in two homes. "Your family" fits all of them.

These are habits, not rules to get told off about. If "ask your mum" slips out, don't worry, just carry on.

# After this course
- **[Microbit Blocks to Python](../2%20-%20Microbit%20Blocks%20to%20Python/README.md)** (the follow-on course): the same kinds of projects, but students flip from Blocks to Python in MakeCode and slowly start typing instead of dragging. The "peek at the Python" at the end of Week 5 is a preview of that.
- Students who want their own micro:bit: links on the [student page](students.md#want-to-keep-going-at-home). They can carry on in the simulator for free without one.
- Students getting a micro:bit for Christmas (or another winter celebration): point them at [christmas_lights.md](christmas_lights.md): they'll have started it in Week 6. It builds on Weeks 3, 5 and 6 (sensors, radio, wiring), works in the simulator without a strip, and flips to Python as a taster for the follow-on course. Worth a mention in the last week before the holidays.
