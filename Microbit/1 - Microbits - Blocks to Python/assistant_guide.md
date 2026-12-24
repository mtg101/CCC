# micro:bits: Blocks to Python: Assistant's Guide
For the teacher and assistants: how each class runs, helping in class, downloading, and notes week by week. Back to the [course summary](README.md) · The [student page](students.md) · The [cheat sheet](cheatsheet.md)

It's written for our club (Catford Coding Club, with Kuro teaching), so it names our kit, our rooms and Kuro's own demos. **Teaching it yourself, or running it at another club?** Start with [Running it yourself](#running-it-yourself): what the teacher does, what's Kuro's own and what to use instead, and what to change for your building.

# How the course works
The course is built on the lessons in [Scratch 2026-11/learnings.md](../../Scratch%202026-11/learnings.md), and above all on [the one-off micro:bit class we ran in December 2026](../../Scratch%202026-11/learnings.md#microbits-class-5-12-december-they-loved-it-and-raced-through-it) (the last week but one of our first Scratch course): students loved it and raced through a whole page of tutorials in an hour, beginners included. So this course moves fast:
- **Fast feedback**: something on the micro:bit lights up, moves or beeps within 5 minutes of sitting down. Every week.
- **Short pages, lots to do**: each week's page is the Start here step, a short **Today** list (the core: a good hour) and **More** for those who find it easy (Week 6, one treasure hunt built in order, has no separate Start here: its first step, the beacon, is Today's step 1, on its own page). Each step is a link to its own tutorial page, like MakeCode's tutorials, so the week's page stays short. Nobody's expected to finish More.
- **Understand it, get creative**: "change it" questions about the *code*, not just which picture to show.
- **Trickle-in friendly**: students arrive over the first 10 minutes or more, so there's no big intro and no waiting for everyone. The Start here step is on each week's page, so late arrivals can start without us.
- **Finished code, for missed classes and home only**: Weeks 3 to 6 each have a finished code page ([Week 3](tutorials/w3_finished_code.md) · [4](tutorials/w4_finished_code.md) · [5](tutorials/w5_finished_code.md) · [6](tutorials/w6_finished_code.md), linked from Before you go): every tutorial's program, ready to copy and paste, and Weeks 1 and 2 (in Blocks) a finished projects page ([Week 1](tutorials/w1_finished_projects.md) · [2](tutorials/w2_finished_projects.md)): MakeCode share links to every project, finished, for a student who missed a class or wants to play at home. Not in class: if you see a student pasting it, steer them back to typing, and help with what they're stuck on. (Not the challenges: those stay challenges.)
- **One template, not six scripts**: every class runs the same way.
- **No show and tell to the class**: students show their family at pickup instead. Showing the class leaves students who are behind feeling bad.
- **No headphones.** Students get told to be quiet far too often: the micro:bits beep, and that's fine. Agree a "hands off, silence" signal for when you need the room. The exceptions are optional: in Week 2 (the fruit piano and clips) and Week 5 (the Techno:bit tracker), students *may* try a speaker or the club's headphones on crocodile clips, but nobody has to.
- **Everyone is "they"**, and it's "show your family", not "show your parents" (see [A note on words](#a-note-on-words)).

Weeks 1 and 2 are Blocks, and get everyone hooked on what the micro:bit can do: the built-in sensors in Week 1, then radio and things clipped on in Week 2. Week 3 shows that every block has a Python version (MakeCode keeps the program in TypeScript, a kind of JavaScript, underneath, and can show it as blocks, JavaScript or Python: same program, different writing). Week 4 is the "why would you type?" lesson: students find out for themselves where text wins (long lists, repeating things, find and replace, sharing code) and where blocks are still nice. Weeks 5 and 6 are real Python, with no blocks to fall back on: talking, a loop instead of events, finding bugs with `print`, and the light strip (one between two), then a radio treasure hunt in pairs, across the floor.

We don't go deep into Python: that's for the club's own Python course (algorithms and data structures, on Raspberry Pis: small, cheap computers made in the UK for learning to code, used with a screen, keyboard and mouse; run by another teacher). Here the aim is "these blocks can be written like this, and look how much easier some things are in text".

# The class template (every week)

| Time | What | Notes |
|---|---|---|
| As each student arrives | **Welcome + Start here** | "Hi, grab a seat and a micro:bit, open this week's page, do Start here. Shout if you get stuck." 30 seconds, max. Late arrivals do exactly the same, whenever they get here. |
| First 10 minutes for each student | **Everyone gets a win** | Assistants go round making sure each student gets the Start here step working, first in the simulator, then on a real micro:bit. Spot students who find it too easy and point them at **More**. |
| Most of the hour | **Today, then More** | Each week's page is short: the Start here step, a **Today** list of 3 to 5 steps, then **More** for anyone who finishes. Each step is a link to its own tutorial page (ours, in [tutorials/](tutorials/); Week 1's steps are bullets on its page, linking straight to MakeCode's own tutorials, and Week 3's first three steps, the start of Python, are written out on its page), which opens in a new tab, so the week's page stays open behind it. Today is the core: getting through it is a good hour, and nobody's expected to finish More. Ask "what could you change?" whenever someone finishes something. |
| Last 5 minutes | **Show your family**, and **Share** | Leave something running on the micro:bit to show at pickup. No show and tell to the class. Weeks 1 to 4: **Share** (QR code, or the link on paper) to carry on at home; Weeks 5 and 6: the [take-your-code-home page](https://mtg101.github.io/CCC/code) (paste the code in, scan its QR code). Weeks 2 and 5: unclip strips and clips, back in the bags. (Week 6: a 2-minute chat first, on how real programmers work.) |

## Every week: the "change it" questions
When a student says "I'm done", don't hand them the next thing straight away. Ask one of these first:
- What happens if you change *that number*? Guess first, then try it.
- Can you make it happen on a *different* button / shake / tilt?
- Can you make it do it *twice*? *Forever*? Only *sometimes*?
- What would you add to make it a *game*? A score? A timer?
- (Weeks 3 and 4) What does that line of Python do? What happens if you change it, then flip back to Blocks?
- (Weeks 5 and 6) What does that line do? What happens if you delete it, or move it out of the indent?

Done everything, More too, and no ideas of their own? **Ask them to help someone** who's stuck, with the same rule as us: let the other student drive, point and ask questions, never take their mouse or keyboard. Explaining it is the best way to really learn it. Ask first: helping is an offer, never a job. (Our pages have a lot in most weeks, so this should be rare.)

## Pairs weeks (2, 4 and 6)
The paired class in the November course worked really well, and the assistants liked it. Each pair has two micro:bits and two laptops, and they work like this (it's on the handouts too):
1. **Agree the plan and the test**: "we'll make A send a 1, and test it by pressing A and seeing 1 on the other micro:bit."
2. **One builds, the other tests**, then they swap.
3. **Stuck?** Talk to each other first, then work out together what to ask an assistant.

Pair students who'll get on, and mix confidence levels where you can. An odd number? A three works fine for radio, or a student pairs with an assistant's micro:bit.

## Helping in class
The [Assistant's guide](../../Intro%20Scratch%20Course/assistant_guide.md) for the Intro Scratch Course works here too, apart from the Scratch bugs. The short version:
- **Let them drive.** Keep your hands off their mouse. Point and ask questions.
- **Ask what they're trying to do, and what isn't working.** Teach them to ask for help the same way.
- **Watch for the quiet ones.** Some students work silently and never ask. Go over, ask what they're making, and ask the "change it" questions once it works.
- **"Predict first":** from Week 3, the tutorials have **Predict first** lines just before a run. Ask the student to say their guess out loud before they run it: a wrong guess is where the learning happens.
- **"Your turn":** each week from 3 to 6 has one task with no code given, so students write it themselves. Don't type it for them: point at the hint, and ask which earlier program does something like it. The week's card says where it is and what a good answer looks like.
- **Make it work for everyone.** Before Week 1, ask the Club Manager about any needs (epilepsy and flashing lights, hearing, colour vision). Name things by where they are as well as their colour (the strip's wires, the editors' colours), for colour-blind students. A student who can't hear well can show results on the lights too. Crocodile clips are fiddly: offer "you aim, I squeeze", and hold the fruit down with Blu Tack. Read Week 6's rules aloud before anyone leaves the room, and give a 5-minute warning before time.
- **Can't fix it?** Ask another assistant, then the teacher. No shame in either.
- **Struggling with Python?** Some students may not be ready to type Python (the club's email advertised a micro:bit course, not a Python one). Blocks is always allowed: never insist on typing. Weeks 3 to 6 each have a **Struggling with Python?** section on the handout: in Weeks 3 and 4, build it in Blocks and flip, and be the Blocks partner; in Weeks 5 and 6, a Blocks page of its own, in MakeCode: [Week 5 in Blocks](tutorials/w5_blocks.md) (four sounds at once, the light strip with their own block, a story chosen with A and B) and [the treasure hunt in Blocks](tutorials/w6_blocks.md) (the same hunt, with a beacon and detector in Blocks). A student who isn't ready in Week 3 probably has Weeks 1 and 2's More left to do: improvise around it.

## Arriving late or missing a week
- **Every week stands alone.** Nobody needs last week's project.
- **Late?** Same welcome, same Start here step. Don't hold anyone back to catch them up.
- **Pairs weeks:** a latecomer joins a pair as a three, pairs with another latecomer, or uses an assistant's micro:bit as their partner.

## Downloading to the micro:bit (the bit that goes wrong)
In the one-off micro:bit class in December 2026 this went smoothly, but here it is in full:
1. Plug the micro:bit into the laptop with the USB cable.
2. **The first time** (and after swapping laptop or micro:bit), click **Download** in Chrome or Edge: MakeCode asks to pair, then the browser lists the micro:bit: pick it and click **Connect**. **After that**, **Download** sends straight to the micro:bit. If the pairing doesn't start, click the **...** next to **Download** and choose **Connect device**. Step by step, with screenshots: [connecting.md](../connecting.md).
3. If that doesn't work: click **Download**, then drag the `.hex` file onto the **MICROBIT** drive.
4. **Weeks 5 and 6 (python.microbit.org):** **Send to micro:bit** pairs the same way. The first send is slow, because it puts MicroPython onto the micro:bit. If it won't work, **Save** and drag the file onto the **MICROBIT** drive.
5. **Week 5, the [Techno:bit tracker](https://mtg101.github.io/Techno-bit/tracker/):** **Send to micro:bit** pairs the same way, in Chrome or Edge, and the song plays at once (**B** stops it). If it won't work, **Download .hex** and drag the file onto the **MICROBIT** drive.

Everyone should try their code in the **simulator** first. It's faster than downloading, and it's how students carry on at home.

### "It's not working" checklist
- Won't pair or send? Close other tabs that use the micro:bit (MakeCode, the Techno:bit tracker, python.microbit.org): only one page can hold it at a time.
- Laptop battery running out? Plug it into one of the club's USB-C chargers (see [Before each class](#before-each-class)).
- Did they download the latest version? (The simulator updates by itself; the real micro:bit doesn't.)
- Is the USB cable a *data* cable? Charge-only cables are the #1 time-waster. Swap it.
- Battery pack switched on, batteries not flat?
- Radio: is the pair on the **same radio group number**, and nobody else on it?
- Light strip: is pin 1 on the JST lead's **green** wire (the middle one), 3V on **red** and GND on **white**? Is the lead pushed fully onto the strip's plug, and does each clip grip bare wire, firmly (a loose clip shows only red)? Nothing lights: check the brightness isn't 0, then the clips. A micro:bit that keeps restarting when the lights come on: fewer lights, or lower brightness.
- Light strip blocks show errors ("no strip variable"), or the micro:bit shows a sad face and **989**: **set strip to NeoPixel...** is missing, or not at the top of **on start**. It makes `strip`, so it comes before every other strip block.
- Light strip flickers when there's sound? It must be on pin 0 (sound goes out of pin 0 too): move its clip to pin 1, and change the code's pin to match.
- Fruit piano does nothing? The student must hold the GND fruit (or the GND clip) with one hand while tapping the others. Still nothing? Work through the tutorial's [Nothing plays?](tutorials/w2_fruit_piano.md#code-it) steps: clip to clip first, then the GND orange, then each fruit, to find the broken bit.
- Python won't run? Look at the red underline (Weeks 3 and 4) or the error under **Show serial** (Weeks 5 and 6): usually indentation (the spaces at the start of a line), a missing `:` or bracket, or a capital letter in the wrong place. The cheat sheet's [When it goes wrong](cheatsheet.md#when-it-goes-wrong) has the common messages, what they mean and a 4-step routine.
- Can't see all of MakeCode? The school's touchscreen laptops have tiny screens: zoom the browser out (**Ctrl** and **-**; **Ctrl** and **0** puts it back), or press **F11** for full screen.

## Before the course
A checklist with dates. At our club the kit's already bought and in the cupboard; running it somewhere else, start with [BOM.md](BOM.md) about 4 weeks ahead (most of it comes from Amazon in a few days).

**3 weeks before**
- **At most 12 students in a class** (safeguarding rules). The kit is planned for 12, plus 2 spare micro:bits (see [KIT.md](KIT.md)).
- **Check the kit's all there** (see [KIT.md](KIT.md)) and prepare the strips (see [KIT.md](KIT.md#assistant-prep)). Only the fruit is bought each time.
- **Ask the Club Manager** (only the Club Manager contacts families: safeguarding rules, so don't email them yourself):
  - to send families the [student page](students.md) link, and mention that students don't need their own micro:bit (everything works in the simulator at home), and that there are no logins: students carry on at home with a Share link in MakeCode (Weeks 1 to 4), scanned as a QR code or copied onto paper, and in Python (Weeks 5 and 6) with a QR code from our take-your-code-home page, mtg101.github.io/CCC/code: a family's phone at pickup helps ([Keeping your projects](../saving.md));
  - about any students' needs: epilepsy and flashing lights (the strips), hearing (the micro:bits beep and talk), colour vision (the strip's wires), or a quieter seat;
  - who buys replacement **AAA batteries** (there's no stock in the cupboard).
- **Assistants new to Python** (they know Blocks): an hour on their own in the simulator, no micro:bit needed: Week 3's [type one yourself](week_3.md) and [bug hunt](week_3.md), then Week 5's [What's different](tutorials/w5_whats_different.md) and [When it goes wrong](tutorials/w5_when_it_goes_wrong.md), with the cheat sheet's [When it goes wrong](cheatsheet.md#when-it-goes-wrong) open. That's the help they'll be asked for most.

**The week before Week 1**
- **Click through every week's links on the club laptops.** MakeCode sometimes renames or moves tutorials.
- **Brief the assistants:** send them this guide and the student page.
- **Write the radio group numbers on sticky notes** once (see [Radio group numbers](#radio-group-numbers)), and keep the pad with the kit.
- **AAA batteries:** each battery pack takes 2. Check they're not flat, and have a spare set or two.

**Before Week 2 and Week 5:** the strip bags packed and checked (a strip lights up on its clips). **The day before Week 2:** buy the fruit (see [BOM.md](BOM.md)).

**Before Week 6:** the batteries again (two micro:bits per pair run on them all hour), and the 2 spare micro:bits loaded with the ready-made beacon and detector (see [Week 6](#week-6-radio-treasure-hunt-pairs)). Which rooms are ours is worked out on the day.

## Before each class
Set up the laptops before students arrive. They're the school's, and live in the charging trolley, which can't come to the tables, so a laptop that runs out in class can't go back in.
1. **Check each laptop's battery.** If one is low, leave it in the trolley to charge and take another.
2. **Log in** and open this week's page in Chrome or Edge.
3. **Put the club's USB-C laptop chargers out** (see [CUPBOARD.md](../../CUPBOARD.md#usb-c-power-supplies)), ready for any laptop that runs low during class.
4. **Put the week's TV page on the big TV**: `mtg101.github.io/CCC/mb-btp-N/tv` (N is the week, so `mb-btp-3/tv` in Week 3). It shows the week's title, what we're doing today and the short link in giant letters, so students can find the page.
5. **The big TV is a touchscreen**, handy for showing things, but the touch only works when your laptop's screen is **mirrored** (duplicated) to it, not **extended** onto it (on Windows: **Windows key + P**, then **Duplicate**). Showing a demo on it? Mirror the screen first.

# Running it yourself
For a teacher who isn't Kuro, or another club. The course doesn't depend on Kuro: everything students use is on the [KIT list](KIT.md), and every program on the pages is tested in the real editors every week.

## The teacher's jobs
Assistants go round helping; the teacher runs the room as well:
- **Week 1:** welcome everyone, and tell them where the toilets are and what to do if the fire alarm goes. Agree the "hands off, silence" signal (a raised hand works). Pair students up for Weeks 2, 4 and 6 (see [Pairs weeks](#pairs-weeks-2-4-and-6)).
- **Every week:** the TV page on the big TV before anyone arrives (see [Before each class](#before-each-class)), and an eye on the clock against the week's rough timings (each week's card), moving people on where they've got stuck.
- **Stop the room** only for these (everything else is on the pages):
  - Week 1: the 2-minute demo, once most have arrived.
  - Week 2: radio group numbers matter ("only your own number"), and unclipping at the end.
  - Week 4: the "when would you still use Blocks?" chat at the end.
  - Weeks 2 and 5: unclip the strips and clips 5 minutes before the end, back in the bags.
  - Week 6: the hunt's rules, read aloud before anyone leaves the room; call time 10 minutes before the end; then the chat and the what's next demo.
  - Every week: 5 minutes before the end, take your code home (Share, or the take-your-code-home page).

## Kuro's own kit, and what to use without it
A few things in the guide are Kuro's own. None is needed for students' steps:

| Kuro's | Used for | Without it |
|---|---|---|
| The [Techno:bit](https://github.com/mtg101/Techno-bit) band (micro:bits playing together) | Week 1's demo | Run it on the club's micro:bits before they're handed out, or show a light strip running a rainbow and a Techno:bit tracker song ([?fresh](https://mtg101.github.io/Techno-bit/tracker/?fresh), **Send to micro:bit**) on one micro:bit. |
| A breadboard with an OLED screen and light strips | The demos in Weeks 1 and 6 | Leave it out, or show [Python Hackers](../2%20-%20Microbits%20-%20Python%20Hackers/README.md)'s pictures on the TV. |
| A speaker on an aux lead | Optional sound on clips (Weeks 2 and 5) | The club's wired headphones, or nothing: sound on clips is optional. |
| A wire stripper | Stripping the strips' JST leads, once | Ours are already stripped. Another club: on the [KIT list](KIT.md#assistant-prep). |
| A [Keyestudio robot](../2%20-%20Microbits%20-%20Python%20Hackers/robot/keyestudio_robot.md) | Week 6's what's next demo | Leave the robot out: tell them what the next course does, and show its README on the TV. |
| His own micro:bit | Showing things, and testing | One of the 2 spares (in Week 6 they're the ready-made beacon and detector). |

## Our building, and yours
Some things are our club's, and another club changes them:
- **Week 6's hunt goes round the building**, by our rules: stay on our floor, don't cross the bridge, only our rooms (on [week_6.md](week_6.md) and this guide's [Week 6 card](#week-6-radio-treasure-hunt-pairs)). Somewhere else: agree with your venue where pairs may go, and change those lines on the Week 6 handout and card to match. Only one room? Hide the beacons in it: the levels still change from one corner to another, and it's a shorter walk.
- **Week 6's safety:** our rules for pairs out of the room are on the [Week 6 card](#week-6-radio-treasure-hunt-pairs), and they're our club's. **Check your own club's or school's safeguarding rules**, and follow them where they differ. Things to think about: how many adults you need, and where they stand; a list of pairs to tick at the start and at call time; what happens if the fire alarm goes while pairs are out; whether families are told beforehand; and a student on their own joining a pair as a three, so no adult goes round alone with one student.
- **Laptops:** ours are the school's, in a charging trolley, with the club's USB-C chargers for the tables. Any laptop with Chrome or Edge works (they can send straight to the micro:bit).
- **The big TV** is a touchscreen, but only when the laptop's screen is mirrored to it. Any screen or projector does for the TV pages.
- **The Club Manager** is the only person who contacts families. At another club, whoever does that job there.

## Radio group numbers
Weeks 1, 2 and 6 use radio, and every pair needs a number of its own, or the class fills each other's screens. Use **11 to 17**, on sticky notes made once and kept with the kit:
- **Week 1:** Micro Chat is between neighbours: each two neighbours share one.
- **Weeks 2 and 6:** each pair keeps one number (a pair that stays together can keep the same one).
- Not 0, 1 or 7: 0 is MakeCode's own, and the pages' examples use 1 and 7, so a pair that forgets to change it would pick up everyone else.

# Week by week, for assistants
One card per week: read this week's before class. **Today** is the core (a good hour); **More** is for anyone who finishes. In Weeks 4 and 5, Today is a **warm up** of small steps (ours, and the micro:bit makers' official projects where one fits) leading to **this week's big project**, called out on the page; More mixes ours and official ones by topic. Each step is its own page in [tutorials/](tutorials/), linked from the week's page. Week 3 is different: its core is the start of Python itself (read it, functions, type it, bug hunt, variables), written out on the week's page, and it has no big project (the pet's in More).

## Week 1: Hello micro:bit
- **Set up:** have the demos running as students arrive: the [Techno:bit](https://github.com/mtg101/Techno-bit) band (Kuro's micro:bits, or run it before the class ones are handed out) and Kuro's breadboard with the OLED and light strips (from [Python Hackers](../2%20-%20Microbits%20-%20Python%20Hackers/README.md)). Once most have arrived, a 2-minute show: "by the end of this course you'll be able to do some of this". In the one-off class in December 2026, the demos got students excited. (Not Kuro? [What to use instead](#kuros-own-kit-and-what-to-use-without-it).)
- **Today:** the Start here step (Flashing Heart), then two paths. **New to the micro:bit:** the tour (MakeCode's own tutorials). **Came to the one-off micro:bit class** (most of the Scratch 2026-11 students): they've done the tour, so straight to **Invent a machine**, then the games.
- **More:** the games at the bottom.
- **Watch for:** everyone downloads *something* today. Smiley Buttons has no sounds (the page says so). Hand out radio group numbers for Micro Chat (on sticky notes: one for each two neighbours, see [Radio group numbers](#radio-group-numbers)). Hot Potato and Step Counter need battery packs: "pass it gently".
- **Timing (rough):** Start here by 10 minutes in, the tour or Invent a machine until 5 minutes before the end, then Share.
- **Ask:** for Invent a machine, "when ___ happens, and ___, then ___?" The page has ideas for anyone stuck.

## Week 2: Radio and Clips (pairs)
- **Set up:** a radio group number on a sticky note for each pair. A bag per pair: a light strip, 2 door sensors (one each, with their magnets) and 8 crocodile leads. Fruit: a banana and two easy peelers per pair, bought the day before (see [BOM.md](BOM.md)). A soft pencil (2B or darker) and paper. Optional: Kuro's speaker (with its aux lead: plug one end into the speaker, students clip onto the other) and a box of the club's wired headphones, with wipes.
- **Today:** the radio Start here step, the fruit piano, the light strip (the [light strip guide](christmas_lights.md)'s Wiring it up, Step 1 and Step 2), [a door sensor](tutorials/w2_door_alarm.md) on pin 2 and GND (so the strip stays on pin 1: a tick on **on pin P2 pressed**, a cross on **released**), then joining them together by radio: the door alarm (**on pin P2 released** sends "OPEN", and the partner's micro:bit plays a siren), a remote control for the strip, lights that hear a message, or a long-distance piano. The magnet has to be close and lined up with the sensor, side by side: the most common "it doesn't work".
- **More:** More with clips (a human chain, what conducts, a speaker or headphones on clips), More with radio (Morse code, a guard alarm, a spy sensor, steering a light, a double pair), and More with the light strip (the light strip guide's Steps 3 and 4 and its stretch ideas). Not its Step 5 (flip it to Python): that's Week 3's surprise.
- **Watch for:**
  - Messages going missing, or strangers' messages appearing: always the group number.
  - Fruit piano silent: the student must hold the GND fruit while tapping the others. Still silent? Find the broken bit with the tutorial's [Nothing plays?](tutorials/w2_fruit_piano.md#code-it) steps: touch the two clips together first, then the GND orange and a clip, then each fruit. The clips bite the peel (a pinched-up fold of orange peel, or banana peel near the stalk); nothing goes into the fruit.
  - The strip: **pin 1** to the JST lead's **green** wire (the middle one: handy for colour-blind students, who can go by position), **3V** to **red**, **GND** to **white**, clipped on firmly. Brightness 40 or less, and whole-strip flashes slower than about 3 a second. A micro:bit that keeps restarting: lower the brightness. Strip blocks with errors, or a sad face and **989**: **set strip** must be the first block in **on start**.
  - Speaker or headphones: pin 0 to the plug's tip, GND to the part nearest the cable (on headsets with a microphone, the next part along). Headphones away from ears for the first try, and wiped before they go back.
- **Timing (rough):** radio Start here by 10 minutes in, the fruit piano by 25, the light strip by 35, the door sensor and joining them by 50, then unclip and bag up 5 minutes before the end.

## Week 3: Blocks Are Python Too
- **Today:** flip the dice (the Start here step); then the start of Python, all on the week's page rather than tutorial pages: **1. read your first Python** (a picture of the dice's blocks and its Python: on shake's top says when and its inside says what to do, and Python writes the what first), **2. type one yourself** (the keys first, with a picture of them; typed in three goes, testing after each, with their own picture and words; then flipped to see its blocks; indents by hand with Tab; a table of more blocks), **3. bug hunt** (seven bugs, the last with no squiggle, answers in a fold-out), **4. variables** (the official Counter, built in Blocks and flipped, then a hungry pet, by typing), and **5. functions** (is the name special? rename it in both places, then one; then their own block, **roll**, made in Blocks' Functions drawer, called on shake and on A, and flipped).
- **More:** the hungry pet grown into **a pet to look after**, a big program, about 40 lines in five steps (two needs and a mood with `and`, `or` and `elif`; A and B to look after it; time passing in a forever loop; sleep on the logo with `True`, `False` and `not`; sounds), Guess the Python, the official micro:bit pet (compare it with theirs), Challenges: Python first (seven, getting harder), and the official Graphical dice and Rock, paper, scissors (official ones are built from their MakeCode code, then flipped).
- **The floor:** everyone should get through steps 1 to 4, to variables (Week 4 builds on them). Rough times: Start here 5 minutes, read 10, type 15, bug hunt 10, variables 15; functions if there's time. Someone still reading after 15 minutes: get them typing. Didn't reach variables? Do the hungry pet's first part with them at the start of Week 4.
- **Watch for:**
  - The switch shows **Blocks | JavaScript** until someone on that laptop picks **Python** from the arrow ▾; then the browser remembers. A student seeing `{ }` and `;` is in JavaScript.
  - Flipping doesn't change the program, only how it's shown: make sure everyone gets that ("a clock with hands and a digital clock").
  - Typing is new and slow for some: that's fine. Everyone types button A themselves (that's where they learn the shape); a slow typist can use the trick for B: flip to Blocks, drag in **on button B pressed**, flip back, and type only what goes inside. Some hunt for `_` (Shift + minus) and `"` (Shift + 2): the page has a picture of the keys. When the popup list grabs Enter at the end of a line: Esc, then Enter.
  - Indentation errors, lots of them: treat them as the lesson ("Python uses the spaces to know what's inside what"). Some students have never used the **Tab** key: show them where it is (above Caps Lock), and Shift + Tab to come back out.
  - `global`: students meet it first in the official Counter (and Guess the Python's counter, in More), where MakeCode writes it for them, then type it in the pet. It means the variable inside the `def` is the same box as the one outside.
  - The pet project: the commonest bug is a `global` line missing from a new `def` (a red squiggle on the variable). In Step 4, "replace" means delete the old `show_mood` and `on_forever`, not add a second copy. The sound line in Step 5 is long: point them at the flip-to-Blocks trick.
  - **Your turn** (the pet project, after Step 5): shaking makes the pet dizzy. A good answer is a new `def on_gesture_shake` with `global fun`, an `if fun > 0:` that takes 1 off, and `basic.show_icon(IconNames.SURPRISED)`, joined to the shake by an `input.on_gesture` line like the dice's.
- **Functions:** a function is a named set of instructions, like Scratch's My Blocks. Renaming `on_gesture_shake` to `dice` in both places still works, and in one place only gives a squiggle: the name's just a label, handed over (without brackets) by the when line to run later. `roll()` with brackets runs it now. Functions is under **Advanced** in the blocks list. (Don't hand one function to two events, like `input.on_button_pressed(Button.A, roll)`: it works, but Blocks can't show it and turns it grey. Call it from each event instead, as the page does.)
- **Ask:** "what do you think the Python will look like?" *before* they flip: the guessing is the point. Check each student can say which line is which block, that the word before the dot is the drawer (`basic.` is Basic), and why the order looks back to front (the what, then the when). In the bug hunt, ask after bug 7: "no squiggle, so is it right?"
- **Answers:** in the hungry pet, deleting `global food` gives a red squiggle under `food` ("used before its declaration": without `global`, Python thinks `food` inside the `def` is a new, empty box), and `food = "3"` gives "types not compatible: number and string" on the `food + 1` line (you can't add 1 to words).

## Week 4: Why Type? Blocks vs Python (pairs)
- **Today:** what's a list (the Start here step); warm up with a magic 8-ball two ways, two races (twice as fast with find and replace, then the 7 times table), loops and lists (then the official Poetry generator: find its lists), finding two bugs with the debugger; then the big project, **Copy me**, a memory game in four steps: a list of moves shown by a loop, checking each press against `sequence[position]`, `append` to grow it, and game over with the score. It's this week's ideas in one real game. Finish with "talk about it": flipping Copy me to Blocks is a good way in. Not everyone reaches Copy me: that's fine, the rest can finish it at home from the [finished code page](tutorials/w4_finished_code.md). Don't rush pairs through the debugger to get there.
- **More:** Read the code, the official Magic 8-ball and Activity picker, More jobs two ways (a stick person, a combo score, renaming a variable, sparkles), the official Times tables tester, and Challenges: lists and loops.
- **Missed Week 3's variables?** A student who didn't get to step 4 last week does the [hungry pet](tutorials/w3_hungry_pet.md)'s first part with an assistant before the 8-ball: the lists build on variables.
- **Watch for:**
  - Before the 8-ball, check every pair has tried `answers[3]` on a 3-item list and seen why it fails (in the simulator it scrolls **undefined**: there's nothing at number 3): the `- 1` in `randint(0, len(answers) - 1)` depends on it.
  - In the 8-ball and the races, one partner does Blocks and one Python: make sure they **swap** for the races. It's Blocks against Python, never partner against partner: no timing each other (a slow typist 'losing' teaches the wrong thing). The point lands when they **change** things: adding 4 answers to the 8-ball (Blocks also needs its **pick random** fixing), one find and replace against 7 pause blocks, one number against 12. From loops and lists on, both are in Python: one types, one checks.
  - Find and replace in MakeCode's Python is **Ctrl+H**.
  - **Your turn** (end of loops and lists): a list of names, scrolled one at a time on B. A good answer is a list in square brackets at the top, and an `on_button_pressed_b` with `for name in names:` and `basic.show_string(name)` pushed in under it.
  - Copy me: arrows run together without the `clear_screen()` (two rights in a row look like one); `check` needs `global position` (and `sequence` too in Step 4); and it's a memory game, not a speed one: one press at a time.
  - The debugger: the **bug button** under the simulator, then click left of a line number for a red-dot breakpoint, then the debugger's green restart arrows above the code (the simulator's own restart is greyed out in debug mode), so the code runs again and stops there. It's the one place in the course students can pause code and look inside, so every pair should try it. (Week 5's editor has no debugger: there it's `print`.)
- **Answers:** Read the code: 10; 0, 1, 2; fish; 10; 25. The debugger's two bugs: `randint(0, 5)` (should be 1 to 6), and button **B** where it should be **A**. Challenge 3 (pictures at your speed): without the `if speed > 100`, pressing A again and again takes the pause to 0 and below, and the pictures flash past.
- **Timing (rough):** Start here and the 8-ball by 15 minutes in, the races by 25, loops and lists by 35, the debugger by 40, Copy me from 40, the chat at 55.
- **End:** "when would you still use Blocks?", table by table. There's no wrong answer: renaming a variable is one Blocks may win.

## Week 5: Real Python
- **Set up:** the strips and crocodile leads, one strip between two neighbours (we have 7). Optional, for the Techno:bit tracker: Kuro's speaker on its aux lead, and a box of the club's wired headphones, with wipes.
- **Today:** make it talk (the Start here step: the strong opening, something MakeCode can't do); warm up with what's different from MakeCode (starting with a quick look round the editor; the full tour and the official Jukebox are in More), a talking magic 8-ball, when it goes wrong (error line numbers and `print`), the light strip with a function of their own that takes a value (`fill(colour)`: ask "what would you call a function that does *this*?"); then the big project, **a talking adventure**: a story in four steps, built on `choose()` (a function that waits for A or B and `return`s which), a `place` variable and a loop with `if`/`elif` for each place, then gold, a dragon and sounds, and a fifth step to make it their own. Swapping stories with a neighbour is a good end.
- **More:** **four sounds at once** (blocks play one tune at a time; a Techno:bit tracker song sent to the micro:bit plays four: see the grid, send it, listen), then making their own music in the tracker, the full editor tour, the official Jukebox, Challenges: more Python, things only real Python can do, make it sing (then the official Frère Jacques loops), the official Clap lights and Sound meter, and log data like a scientist (then the official Sound logger). Official ones open with Open in Python.
- **Struggling with Python?** [Week 5 in Blocks](tutorials/w5_blocks.md), in MakeCode, the same strips. Python's talking is in its More, a four-line try for anyone tempted.
- **Why real Python?** The page ends with a short section on why MicroPython (talking, four sounds at once, Python's own tricks, bigger programs, and it's the Python used everywhere), linked from the Start here step. Point a student who asks "why not just MakeCode?" at it.
- **Watch for:**
  - **What's different from MakeCode is the step that matters most.** MicroPython has no events: instead of "on button pressed", the program is a `while True:` loop that keeps checking, with an `if` for each thing. Make sure everyone has typed the button program and added B before the 8-ball, or the 8-ball's loop is a mystery.
  - Missing `from microbit import *` or `import speech` at the top.
  - **MakeCode names typed into MicroPython:** `basic.show_number` or `IconNames.HEART` stop it with `NameError: name 'basic' isn't defined` (`input.temperature()` with `AttributeError: 'function' object has no attribute 'temperature'`, as `input` means something else in MicroPython). The [cheat sheet's MicroPython table](cheatsheet.md#micropython-weeks-5-and-6-pythonmicrobitorg) translates them.
  - **An error scrolls across the micro:bit's lights** (in the simulator too), which is slow to read: open **Show serial** under the simulator to see it in full, with its line number. The [cheat sheet](cheatsheet.md#when-it-goes-wrong) explains the common ones.
  - **Your turn** (end of the talking 8-ball): A says "Ask me a question", B something of their own. A good answer adds `if button_a.was_pressed():` and `if button_b.was_pressed():`, each with a `speech.say(...)`, inside the same `while True:` loop as the shake, pushed in as far as its `if`. A second `while True:` loop is the commonest mistake: it never gets there.
  - The speaker is quiet and speech is robotic: hold the micro:bit near your ear, or clip on headphones or the speaker (optional), as for the tracker.
  - Push `print` whenever someone says "it doesn't work": "what's in that variable? Print it." It shows under **Show serial**.
  - **Drivers:** `import neopixel` is the light strip's driver, the same thing as Week 2's MakeCode extension but built into MicroPython (the light strip page says so). Worth a sentence: Python Hackers builds on it, with its own drivers for a screen, a robot and infrared.
  - The strip flickers when there's sound: it must be on pin 0 (sound goes out of pin 0 too). Move its clip to pin 1 and change the code to `pin1`. `twinkle` needs `import random` at the top.
  - The data log: micro:bits left to log stay **in the classroom**.
  - The talking adventure: an indent off by one level puts a place's lines in the wrong `if`; `place = "Forest"` with a capital never matches `"forest"`; and `speech.say` needs words, so the gold needs `str(gold)` (without it, the micro:bit stops with a `TypeError`). `choose()` written twice at one choice (`if choose() == "A":` then `elif choose() == "B":`) waits for two presses: call it once, with `else` for the other button, or keep the answer in a variable (`answer = choose()`). Short of time? Step 3 is a whole game (cave, forest, home): it's fine to stop there.
  - The [Techno:bit tracker](https://mtg101.github.io/Techno-bit/tracker/?fresh) is Today's first step, with talking the main showing of what only MicroPython can do (students from Scratch 2026-11 used it in their Class 6). It starts in MakeCode's blocks: a copy of **on button A pressed** goes grey and stripy (switched off: one per button), and with A and B each playing a melody **in background**, pressing one stops the other's tune and plays its own (blocks have one voice). Then the tracker's **Beat maker**, the same kind of grid as MakeCode's melody editor, with four tabs (Melody, Bass, Harmony, Drums) playing at once, because the player is MicroPython. In Today they don't change the tune: see the grid, **Send to micro:bit**, hear four notes at once, and move on. Making their own beats, the examples and the full Tracker are in More. Use the **?fresh** link: it forgets whatever the last user left on that laptop and opens the Beat maker (Undo brings back a song lost by opening it again). In Scratch 2026-11's Class 6 (before the Beat maker), nobody could make music in the full Tracker, not even the assistants, so the full Tracker is for home. The micro:bit's speaker is too quiet for a classroom: clip on the club's wired headphones (pin 0 to the tip, GND to the part nearest the cable; optional, never required), which also shows how clipping wires onto things just works, and leads into mono and stereo. **Send to micro:bit** sends a song straight to a plugged-in micro:bit V2 in Chrome or Edge; if it won't connect, close the student's other tabs that use the micro:bit (only one page can use it at a time), or **Download .hex** and copy the file onto the MICROBIT drive. Do point out the player is only possible in real MicroPython: blocks can only play one sound at a time, but the player mixes 4 sounds, so one micro:bit plays every track of a song at once.
- **Timing (rough):** talking by 10 minutes in, what's different by 20, the 8-ball by 28, when it goes wrong by 35, the light strip by 45, the adventure from 45; unclip the strips 5 minutes before the end.
- **Answers:** misspelling `answers` as `anwsers` in the talking 8-ball stops it on **line 11** (the `random.choice` line) with `NameError: name 'anwsers' isn't defined`. The theremin's silence (challenge 2): `if button_b.was_pressed(): playing = not playing` at the top of the loop, then `if playing:` before the `music.pitch` line.

## Week 6: Radio Treasure Hunt (pairs)
- **Set up:** two micro:bits per pair (a beacon and a detector), **both with battery packs**, and a sticky note with the pair's group number. Work out which rooms are ours on the day, before class: it changes week to week, with other clubs using them. **The 2 spare micro:bits: a ready-made beacon and detector**, from [the finished code](tutorials/w6_finished_code.md), with batteries, for a pair whose detector isn't working when the hunt starts: lend them only then (change the group number to theirs), so they still get to hunt. Their own can be fixed afterwards. Plus the **what's next demo**'s kit, in a corner (see [below](#the-whats-next-demo)).
- **Today:** the beacon (step 1: no separate Start here this week; one beep a second, set by `sleep(1000)`, each shown with an animation played in the background with `wait=False`: our radio tower, then their own, kept short), build the detector (strength, then smoothing), **measure and tune it** (pairs write down the strength in five places, then choose their own `NEAR` and `FAR` for the 0 to 9 levels), then a pulse (the lights flash bright when a beep arrives, then dim, so a stopped beacon shows) and the sound, then the hunt, then (only if there's time) tune again and hunt again. **Nobody goes hunting** until their detector's level goes up and down as they walk to and from their own beacon. For the hunt, two pairs team up and each sets its detector's group to the other pair's beacon number. One pair hides its beacon while the other waits in the classroom and doesn't watch, then the hunters hunt; then they swap.
- **Measuring:** pairs leave the beacon in the classroom and walk the detector to each place on the [tutorial](tutorials/w6_detector.md#step-3-measure-it)'s list, standing still a few seconds at each. Outside the classroom, pairs follow the hunt's rules (on the handout): stay with your partner, stay on our floor, don't cross the bridge, no classrooms that are in use. They're trusted the way they are to go to the bathroom: assistants wander round, and a pair out of sight for a few minutes is fine. If you're with students in another room, keep the door open, in sight of the corridor where you can. Before class, draw the **class board** on the whiteboard: the five places down the side, a column per pair. Pairs add their numbers, and you ask: are they the same? Why not? (Walls, people standing in the way, which way the micro:bit faces, batteries.) Then they choose `NEAR` and `FAR` from their own numbers, or the class's middle ones. Rough timing: beacon and Steps 1 and 2 by 20 minutes in, measuring and tuning by 35, hunting from 35 to 50 (step 5's second hunt only if there's time), then back for the chat.
- **More:** in three groups. Your hunt, better: make it harder (on the page), Challenges: more radio, and the official Hot and cold game, Proximity beacon and Treasure hunt. More radio and more Python: the official Send a smile, Tell me a secret and Teleporting duck, and Tests that check your code for you. Official ones need the pair's group number added, so they don't pick up the rest of the class. And **Anything micro:bit**: it's the last class, so anything on a micro:bit is fine: a favourite from any week made bigger, or the kit again (bring the Week 2 bags: strips, crocodile leads and door sensors).
- **Last few minutes:** gather everyone back, then a 2-minute chat on [how real programmers work](tutorials/w6_how_programmers_work.md): read out a few of the habits and ask "which of these did you do on this course?" (all of them). Then the 2-minute **what's next** demo ([below](#the-whats-next-demo)). Then [christmas_lights.md](christmas_lights.md) for anyone getting a micro:bit as a present.
- **Watch for:**
  - The simulator can't show distance: test on real micro:bits.
  - **Your turn** (the beacon's Step 2): their own beep animation, with no code given. A good answer is 2 to 4 `Image`s of their own design (drawn on paper first) in the `beep` list, under half a second in all; the built-in images shortcut on the page is fine for anyone short of time.
  - The detector's first steps scroll the strength, which is slow, and the numbers lag behind (messages pile up while it scrolls). That's expected: Step 4's levels fix it. When measuring, wait for the number to settle.
  - `NEAR` must be closer to 0 than `FAR` (-46 and -100, not the other way round), or the levels count backwards. And if `NEAR` and `FAR` are the same number, it divides by zero: Python stops with `ZeroDivisionError`.
  - Out of range, the detector keeps showing its last level. Challenge 2 fixes that.
- **Struggling with Python?** [The treasure hunt in Blocks](tutorials/w6_blocks.md): a beacon and detector in MakeCode (the strength from **received packet signal strength**, then **map** and **constrain** to 0 to 9). A Blocks detector may not hear a beacon made in Python (they send messages differently; not tried yet), so team Blocks pairs up together, or the Python pair makes the Blocks beacon for the hunt: it's quick.
- **Answers:** with `NEAR` -46 and `FAR` -100, `level_for(-73)` is 4 (`27 * 9 // 54`), and changing `min(9` to `min(8` fails the `level_for(NEAR)` test first (on the [Tests](tutorials/w6_tests.md) page, in More). The finished detector is below.
- **Radio messages from `receive_full()` are bytes, not words:** the beacon's `"beep"` arrives as `b'\x01\x00\x01beep'` (3 bytes of radio header, then the word). Challenges that read the message (a secret word, two treasures) need `str(message[3:], "utf8")`, as the challenges page says.
- **Where:**
  - We have most of the second floor (the one the school's signs call "floor 2"). Students stay on that floor, don't cross the bridge over the entrance (those rooms are used by other clubs), and only go into the rooms we've said are ours. Say the rooms out loud before the hunt starts.
  - **Assistants** wander round the rooms in use, and one stays in the classroom. A pair out of sight for a few minutes is fine (they're trusted the way they are to go to the bathroom). Partners stay together, on our floor, not across the bridge, and never in a classroom that's being used. Walk, no running. Beacons go where they can be seen if you look (not in bags, cupboards or anything that closes, not on the floor, nowhere to climb).
  - **Call time** 10 minutes before the end, so everyone is back with both micro:bits, and check nothing is still hidden. The radio goes through walls, so a beacon in the next room still shows a level: that's part of the fun.

### The what's next demo
2 minutes at the end, like Week 1's: what students could do next. Kuro runs it, with his own robot and breadboard (without them, see [Kuro's own kit](#kuros-own-kit-and-what-to-use-without-it)).
- **Before class,** in a corner, out of the hunt's way: Kuro's breadboard from Week 1, and [Kuro's robot](../2%20-%20Microbits%20-%20Python%20Hackers/robot/keyestudio_robot.md), on the track sheet from its box (or a loop of black tape on white paper). Both demos start and stop from the robot's remote too (**OK**), handy if it heads off. Two micro:bits, labelled **Road** ([line_follower.py](../2%20-%20Microbits%20-%20Python%20Hackers/robot/line_follower.py)) and **Pet** ([stop_before_hand.py](../2%20-%20Microbits%20-%20Python%20Hackers/robot/stop_before_hand.py)). The robot has no brain of its own: the micro:bit plugged into it is the brain.
- **The breadboard and the robot:** [Python Hackers](../2%20-%20Microbits%20-%20Python%20Hackers/README.md), the club's next micro:bit course: real circuits, two weeks coding a robot like this one, and how hacking works.
- **Robot trick 1, it follows a road:** the Road micro:bit in, switch on, press **A**: it drives round the tape by itself. Say: "Underneath it has two eyes that only know black or not black. If the left one sees black, turn left; the right one, turn right. That's an `if` in a loop, like the code you wrote." **B** stops it.
- **Robot trick 2, it acts like a pet:** switch off, swap in the Pet micro:bit, switch on, press **A**, and hold your hand out in front of it: it creeps up, stops just short, backs off if your hand comes closer, and follows if it goes away. Say: "The two eyes on the front are a speaker and a microphone: it squeaks too high for us to hear and times the echo, like a bat." **B** stops it.
- **Then:** say they code robots like this in Python Hackers, Weeks 3 and 4 (and hijack one by radio in Week 5), and ask who'd want to come (a show of hands helps us plan). Asked where to get one? The [students page](students.md#want-to-keep-going-at-home) says which robot, and that it works in MakeCode blocks too, not only Python.
## The Week 6 detector, finished
For an assistant to check against, or for a pair who got lost putting the pieces together:

```python
from microbit import *
import radio
import music

radio.on()
radio.config(group=7)   # your beacon's number to test; the other pair's to hunt

readings = []
NEAR = -46   # your "right next to it" number: shows 9
FAR = -100   # your "as far as you're allowed" number: shows 0
def dim():
    for x in range(5):
        for y in range(5):
            if display.get_pixel(x, y) == 9:
                display.set_pixel(x, y, 4)   # about half as bright
while True:
    details = radio.receive_full()
    if details:
        message, strength, time = details
        readings.append(strength)
        if len(readings) > 3:
            readings.pop(0)
        strength = sum(readings) // len(readings)
        level = (strength - FAR) * 9 // (NEAR - FAR)
        level = min(9, max(0, level))
        display.show(level)
        music.pitch(200 + level * 100, 50)
        sleep(150)
        dim()
    sleep(50)
```

## Two kinds of "Python", and why that's OK
MakeCode's Python (Weeks 3 and 4) is a special version that maps exactly onto blocks (`basic.show_string("Hi")`). The official micro:bit Python editor (Weeks 5 and 6) uses MicroPython, which is closer to the Python you'd use on a laptop (`display.scroll("Hi")`). The shape is the same (indentation, `if`, `for`, variables, lists, functions), but it's more than the names:
- **No events in MicroPython.** MakeCode Python reacts to things with a `def` and a line that registers it (`input.on_button_pressed(Button.A, on_button_pressed_a)`), and MakeCode does the watching. MicroPython runs from top to bottom, so the program is a `while True:` loop that keeps checking (`if button_a.was_pressed():`). This is the big jump in Week 5, and the [What's different from MakeCode](tutorials/w5_whats_different.md) page walks through Week 3's button program both ways.
- **Imports:** `from microbit import *`, `import speech` and so on, at the top.
- **Different names** (`display.show` for `basic.show_icon`, `sleep` for `basic.pause`). A useful lesson in itself: **different libraries name things differently, and you can look them up.**

We end in MicroPython because it's the real thing: what students learn there works the same in Python on a Raspberry Pi, which is what the club's Python course uses next.

## Saving work: no logins
**No accounts, no logins** (decided 13 December 2026): nobody signs in to MakeCode on the club's laptops, and we don't ask families to set up Microsoft or Google accounts. The full guide, for students and families: [Keeping your projects](../saving.md).
- **Nobody needs last week's project:** each week is its own small project. MakeCode saves in that laptop's browser: don't rely on it.
- **Make time to take code home at the end of every class:** it's how students carry on at home, and the "Before you go" step on every handout.
- **MakeCode (Weeks 1 to 4): Share.** Click **Share** (the share icon in the top bar), then **Share Project**. MakeCode shows a short link (like `makecode.microbit.org/_AbC123xyz`) and a small **QR code** (click it to make it big): scan the QR code with a phone (a family's at pickup works too), or copy the link onto paper. It opens in MakeCode at home, no account needed.
- **python.microbit.org (Weeks 5 and 6): our take-your-code-home page.** The editor has no share links: projects stay in that laptop's browser (**My projects**, on its **Home** page), and **Save** downloads a file to that laptop, so a different laptop next week won't have them. Instead, students copy their code (click in it, **Ctrl+A**, **Ctrl+C**), paste it into **[mtg101.github.io/CCC/code](https://mtg101.github.io/CCC/code)** in a new tab, click **Make the QR code**, and scan it with a phone (a family's at pickup works too). The code is packed inside the link (nothing uploaded or stored), so it's safe to use on the club's laptops. A long program comes as a few QR codes (**Next QR code**): scan them all with the same phone, and its page joins them. Week 6 is two programs: one QR code for the beacon, one for the detector. On the phone, the page shows the code and says how to send the link on to a computer and put it into python.microbit.org. Leave the QR code on the screen until it's scanned. Step by step, with pictures: [saving.md](../saving.md#the-microbit-python-editor-pythonmicrobitorg-take-your-code-home). No phone at pickup? Everything on those weeks' pages can be typed in again at home, so only their own changes would be missing.
- **The Techno:bit tracker (Week 5)** has its own **Share…**: a QR code with the whole song inside the link (nothing uploaded). A phone scans it, plays the song, and sends the link on to a home computer. The links are too long for paper, so at the end of class, students who made a song scan it with a family member's phone at pickup (or their own). Step by step: [saving.md](../saving.md#songs-from-the-technobit-tracker).

# A note on words
Two small habits that save awkward moments (the same as in the [Intro Scratch Course](../../Intro%20Scratch%20Course/teacher_guide.md#a-note-on-words)):
- **Say "they" when talking about a student**, or just use their name. It's easy to guess wrong from hair or clothes, and "they" is never wrong.
- **Say "your family" rather than "your mum and dad"** or "your parents". Students get picked up by grandparents, one parent, carers, older brothers and sisters, or live in two homes. "Your family" fits all of them.

These are habits, not rules to get told off about. If "ask your mum" slips out, don't worry, just carry on.

# At the end of the course
- Students who want their own micro:bit: links on the [student page](students.md#want-to-keep-going-at-home). They can carry on in the simulator for free without one.
- Students getting a micro:bit as a present: point them at [christmas_lights.md](christmas_lights.md). They'll have started it in Weeks 2 and 5.
