# Intro to micro:bit with MakeCode Blocks
![Under construction](../under_construction.svg)

> **Work in progress.** A first draft, not yet refined or tried in class. The 6-week plan isn't agreed and the kit isn't bought yet (see [PLAN.md](../../PLAN.md)).

A 6-week course where students make a tiny real computer do what they tell it: pictures on the LED screen, buttons, shaking and tilting, light and temperature sensors, sound, radio messages to each other, and finally wiring up their own traffic lights on a breadboard.

- Student page (share this one): [students.md](students.md)
- Kit list: [KIT.md](KIT.md) · Shopping list (draft): [BOM.md](BOM.md)
- Planning status and to-dos: [PLAN.md](../../PLAN.md)
- Week 6 wiring guide: [traffic_lights.md](traffic_lights.md)
- Optional at-home project: [christmas_lights.md](christmas_lights.md), NeoPixel tree lights for students who get a micro:bit as a present
- MakeCode: https://makecode.microbit.org/
- Quick top link: https://github.com/mtg101/CCC

This page is for us helpers. It's built on the lessons in [Scratch 2026-11/learnings.md](../../Scratch%202026-11/learnings.md):
- **Fast feedback**: something on the micro:bit lights up, moves or beeps within 5 minutes of sitting down. Every week.
- **Understand it, get creative**: every week has "change it" questions about the *code*, not just which picture to show.
- **Works for every level**: a quick win everyone can do, then a menu of tutorials from easy to hard, then build-your-own challenges.
- **Trickle-in friendly**: a 30-second welcome, and the quick win is on the student page so late arrivals can start without us.
- **One template, not six scripts**: every class runs the same way. Only the tutorials change.
- **Everyone is "they"**, and it's "show your family", not "show your parents".

## Why micro:bit?
The students already know blocks from Scratch, and a few will have met the micro:bit in Class 5 of the November course. MakeCode blocks look and feel like Scratch, but the code runs on a real device you can hold, shake, wire up and carry across the room. That's instant "I made a thing" magic.

MakeCode also lets you flip any project between **Blocks**, **Python** and **JavaScript**. We don't teach text code in this course, but each week ends with a 1-minute "peek at the Python" so the follow-on course (Microbit Blocks to Python) feels like a small step, not a cliff.

# The class template (every week)

| Time | What | Notes |
|---|---|---|
| 0–5 min (as they arrive) | **Welcome + quick win** | "Grab a seat and a micro:bit, open the student page, do this week's quick win." 30 seconds, max. Late arrivals do the same. |
| 5–10 min | **Show the class** | Once most are in, one helper shows the quick win on the projector and asks the "change it" questions out loud. |
| 10–50 min | **Pick a tutorial** | Students choose from the week's menu, easiest first. Helpers circulate asking "what could you change?" whenever someone finishes a tutorial. |
| 50–55 min | **Show & tell** | 2–3 students show something. Fine to do this while families are arriving: they love seeing it. |
| 55–60 min | **Peek at the Python** | Click the **Python** tab on one student's project. "Same program, written as text. That's the next course." No explanation needed. |

## Every week: the "change it" questions
When a student says "I'm done", don't hand them the next tutorial straight away. Ask one of these first:
- What happens if you change *that number*? Try it, then guess before you download.
- Can you make it happen on a *different* button / shake / tilt?
- Can you make it do it *twice*? *Forever*? Only *sometimes*?
- What would you need to add to make it a *game*? A score? A timer?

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

## School WiFi
MakeCode runs in the browser and keeps working once the page has loaded, so open https://makecode.microbit.org/ on every laptop before class while the hotspot is up. There's also an offline MakeCode app for Windows if the WiFi is really bad (search "MakeCode micro:bit offline app").

# The six weeks

## Week 1: Hello micro:bit (LED screen + buttons)
**Big idea:** code makes a real thing do what you say, and you're in charge of when.

- **Quick win:** [Flashing Heart](https://makecode.microbit.org/#tutorial:/projects/flashing-heart). Try it in the simulator, then download it to a real micro:bit.
- **Tutorial menu:**
  - [Name Tag](https://makecode.microbit.org/#tutorial:/projects/name-tag): scroll your name
  - [Smiley Buttons](https://makecode.microbit.org/#tutorial:/projects/smiley-buttons): different faces on A, B and A+B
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
  - [Heads Guess!](https://makecode.microbit.org/#tutorial:/projects/heads-guess) (harder: uses tilt and a word list)
- **Change it:** make a 12-sided dice. Make the dice show dots instead of numbers. Make rock-paper-scissors-lizard-Spock.
- **Build your own:** a "magic 8-ball" that shows a random answer (Yes / No / Ask again) when shaken.
- **Helper notes:** students who did Dice in the November course can go straight to the menu. Variables appear here for the first time (Step Counter, Rock Paper Scissors): ask "what's stored in that box, and when does it change?"

## Week 3: Sensors (light, temperature, compass, touch)
**Big idea:** the micro:bit can measure the world, and **if** blocks let it decide what to do about it.

- **Quick win (build it, no tutorial):** two blocks. **on button A pressed** → **show number (temperature)**. Then do the same on B with **light level**. Cover the screen with your hand and press B again.
- **Tutorial menu:**
  - [Love Meter](https://makecode.microbit.org/#tutorial:/projects/love-meter): touch the pins
  - [Compass](https://makecode.microbit.org/#tutorial:/projects/compass)
  - [Clap Lights](https://makecode.microbit.org/#tutorial:/projects/v2-clap-lights): uses the microphone (V2 only)
- **Change it:** turn the light-level number into a night light: **if** it's dark, show a sun, **else** clear the screen. What number counts as "dark"? Test it!
- **Build your own:** a "too hot / too cold / just right" thermometer, or a burglar alarm that goes off when someone opens a dark drawer or box.
- **Helper notes:** the temperature sensor reads the *chip* temperature, so it's a couple of degrees off. That's a good conversation, not a problem. Holding it warms it up.

## Week 4: Make some noise (speaker + music)
**Big idea:** sound is just numbers too: notes, beats and how long they last.

- **Quick win (build it, no tutorial):** **on button A pressed** → **play melody** (pick one). Then make B play a *different* one.
- **Tutorial menu:**
  - [Pet Hamster](https://makecode.microbit.org/#tutorial:/projects/v2-pet-hamster): a pet that reacts to you (V2)
  - [Countdown](https://makecode.microbit.org/#tutorial:/projects/v2-countdown) (V2)
  - [Clap Lights](https://makecode.microbit.org/#tutorial:/projects/v2-clap-lights), if they didn't do it last week (V2)
- **Change it:** write your own tune with **play tone** blocks. Play the start of a song everyone knows and see if the class can guess it.
- **Build your own:** a light theremin. In a **forever** loop, play a tone where the pitch comes from **light level** (try multiplying it by 4). Wave your hand over it. Or use tilt for pitch instead!
- **Helper notes:** 15 micro:bits beeping at once is loud. Agree a "hands off, silence" signal at the start of class. V1 micro:bits need headphones or a buzzer on pin 0 for sound (see [KIT.md](KIT.md)). **No headphones?** Students play their tunes in the MakeCode simulator instead: it plays through the laptop's speakers. For the music fans: [Techno:bit](https://github.com/mtg101/Techno-bit) is the demo to finish on.

## Week 5: Radio (talk to each other)
**Big idea:** micro:bits can send messages to each other without wires, and the *group number* decides who's listening.

- **First, set up groups:** each table gets a radio group number on a sticky note (1, 2, 3...). Nobody uses a number that isn't theirs.
- **Quick win (build it, no tutorial):** **on start** → **radio set group** (your number). **On button A pressed** → **radio send string "hi"**. **On radio received string** → **show string**. Download to two micro:bits and press A.
- **Tutorial menu:**
  - [Micro Chat](https://makecode.microbit.org/#tutorial:/projects/micro-chat)
  - [Hot Potato](https://makecode.microbit.org/#tutorial:/projects/hot-potato): a game for a group
  - [Morse Chat](https://makecode.microbit.org/#tutorial:/projects/v2-morse-chat): send Morse code (V2)
- **Change it:** send a *picture* instead of words (send a number, and the receiver chooses a picture for each number). Make it beep when a message arrives.
- **Build your own:** a class voting machine. Everyone presses A for yes or B for no, and one "counter" micro:bit adds up the votes.
- **Helper notes:** if messages go missing or strangers' messages appear, it's always the group number. Finish with a whole-class game: one helper micro:bit sends "now!" and everyone's micro:bit reacts.

## Week 6: Traffic lights (breadboard + LEDs)
**Big idea:** the pins let code control things *outside* the micro:bit. This is how robots, lights and gadgets work.

- **Quick win:** blink one LED with crocodile clips. Follow Step 1 of [traffic_lights.md](traffic_lights.md). It works in a couple of minutes, no breadboard needed.
- **Main build:** red, yellow and green LEDs running the real UK traffic light sequence (red, red+amber, green, amber, red). Steps 2 and 3 of [traffic_lights.md](traffic_lights.md).
- **Change it:** make the green light last longer. What's the UK sequence vs the one in other countries?
- **Build your own (stretch):**
  - A pedestrian crossing: press A to cross, the lights change, a beep plays and a walking person shows on the screen.
  - Move it onto a breadboard with an edge-connector breakout (Step 4).
  - Radio traffic lights: one micro:bit is the "control room" and changes another table's lights by radio (Week 5 + Week 6!).
- **Backup class: no kit needed.** If the breadboard kit hasn't arrived, isn't enough to go round, or goes missing, run [Traffic lights without wires](traffic_lights.md#no-kit-today-traffic-lights-without-wires) instead. It's the same sequence on the micro:bit's screen (top row red, middle amber, bottom green), plus touching the pins as a "car waiting" sensor. It needs only laptops, micro:bits and cables, so it also works for anyone left without a set.
- **Helper notes:** students work in pairs this week to share kit. Put LEDs and resistors in small pots per pair so nothing ends up on the floor. Families picking up love a room full of blinking traffic lights, so leave them running at the end.

# After this course
- **[Microbit Blocks to Python](../2%20-%20Microbit%20Blocks%20to%20Python/README.md)** (the follow-on course): the same kinds of projects, but students flip from Blocks to Python in MakeCode and slowly start typing instead of dragging. Every "peek at the Python" in this course is a preview of that.
- Students who want their own micro:bit: links on the [student page](students.md#want-to-keep-going-at-home). They can carry on in the simulator for free without one.
- Students getting a micro:bit for Christmas (or another winter celebration): point them at [christmas_lights.md](christmas_lights.md). It builds on Weeks 3, 5 and 6 (sensors, radio, wiring), works in the simulator without a strip, and flips to Python as a taster for the follow-on course. Worth a mention in the last week before the holidays.
