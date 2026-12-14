# micro:bits: Blocks to Python: Assistant's Guide
For the teacher and assistants: how each class runs, helping in class, downloading, and notes week by week. Back to the [course summary](README.md) · The [student page](students.md) · The [cheat sheet](cheatsheet.md)

# How the course works
The course is built on the lessons in [Scratch 2026-11/learnings.md](../../Scratch%202026-11/learnings.md), and above all on [the one-off micro:bit class we ran in December 2026](../../Scratch%202026-11/learnings.md#microbits-class-5-12-december-they-loved-it-and-raced-through-it) (the last week but one of our first Scratch course): students loved it and raced through a whole page of tutorials in an hour, beginners included. So this course moves fast:
- **Fast feedback**: something on the micro:bit lights up, moves or beeps within 5 minutes of sitting down. Every week.
- **Lots to do, and more for those who find it easy**: every week has more than anyone can finish, with "invent your own" at the end.
- **Understand it, get creative**: "change it" questions about the *code*, not just which picture to show.
- **Trickle-in friendly**: students arrive over the first 10 minutes or more, so there's no big intro and no waiting for everyone. The quick win is on each week's page, so late arrivals can start without us.
- **One template, not six scripts**: every class runs the same way.
- **No show and tell to the class**: students show their family at pickup instead. Showing the class leaves students who are behind feeling bad.
- **No headphones.** Students get told to be quiet far too often: the micro:bits beep, and that's fine. Agree a "hands off, silence" signal for when you need the room. The one exception is optional: in Week 2, students *may* try a speaker or the club's headphones on crocodile clips, but nobody has to.
- **Everyone is "they"**, and it's "show your family", not "show your parents" (see [A note on words](#a-note-on-words)).

Weeks 1 and 2 are Blocks, and get everyone hooked on what the micro:bit can do: the built-in sensors in Week 1, then radio and things clipped on in Week 2. Week 3 shows that blocks *are* Python. Week 4 is the "why would you type?" lesson: students find out for themselves where text wins (long lists, repeating things, find and replace, sharing code) and where blocks are still nice. Weeks 5 and 6 are real Python, with no blocks to fall back on: talking, singing and the light strips on your own, then a radio treasure hunt in pairs, across the floor.

We don't go deep into Python: that's for the club's own Python course (algorithms and data structures, run by another teacher). Here the aim is "these blocks can be written like this, and look how much easier some things are in text".

# The class template (every week)

| Time | What | Notes |
|---|---|---|
| As each student arrives | **Welcome + quick win** | "Hi, grab a seat and a micro:bit, open this week's page, start with the quick win. Shout if you get stuck." 30 seconds, max. Late arrivals do exactly the same, whenever they get here. |
| First 10 minutes for each student | **Everyone gets a win** | Assistants go round making sure each student gets the quick win working, first in the simulator, then on a real micro:bit. Spot students who find it too easy and point them further down the page. |
| Most of the hour | **Work down the page** | Each page goes from easy to hard, then "invent your own". Ask "what could you change?" whenever someone finishes something. Week 1's tutorials are MakeCode's own step-by-step ones. |
| Last 5 minutes | **Show your family** | Leave something running on the micro:bit to show at pickup. No show and tell to the class. |

## Every week: the "change it" questions
When a student says "I'm done", don't hand them the next thing straight away. Ask one of these first:
- What happens if you change *that number*? Guess first, then try it.
- Can you make it happen on a *different* button / shake / tilt?
- Can you make it do it *twice*? *Forever*? Only *sometimes*?
- What would you add to make it a *game*? A score? A timer?
- (Weeks 3 and 4) What does that line of Python do? What happens if you change it, then flip back to Blocks?
- (Weeks 5 and 6) What does that line do? What happens if you delete it, or move it out of the indent?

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
- **Can't fix it?** Ask another assistant, then the teacher. No shame in either.

## Arriving late or missing a week
- **Every week stands alone.** Nobody needs last week's project.
- **Late?** Same welcome, same quick win. Don't hold anyone back to catch them up.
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
- Laptop battery running out? Plug it into one of the club's USB-C chargers (see [Before each class](#before-each-class)).
- Did they download the latest version? (The simulator updates by itself; the real micro:bit doesn't.)
- Is the USB cable a *data* cable? Charge-only cables are the #1 time-waster. Swap it.
- Battery pack switched on, batteries not flat?
- Radio: is the pair on the **same radio group number**, and nobody else on it?
- Light strip: is pin 0 on the cable's **yellow** wire, 3V on **red** and GND on **black** (not white)? Is the cable pushed fully into the strip's plug? Nothing lights: check the brightness isn't 0, then the clips. A micro:bit that keeps restarting when the lights come on: fewer lights, or lower brightness.
- Light strip flickers when there's sound (Week 5)? Sound goes out of pin 0 too: add `pin=None` to the sound (`music.play(music.NYAN, pin=None)`).
- Fruit piano does nothing? The student must hold the GND fruit (or the GND clip) with one hand while tapping the others.
- Python won't run? Look at the red underline: usually indentation (the spaces at the start of a line), a missing `:` or bracket, or a capital letter in the wrong place.
- Can't see all of MakeCode? The school's touchscreen laptops have tiny screens: zoom the browser out (**Ctrl** and **-**; **Ctrl** and **0** puts it back), or press **F11** for full screen.

## Before the course
- **At most 12 students in a class** (safeguarding rules). The kit is planned for 12, plus 2 spare micro:bits (see [KIT.md](KIT.md)).
- **Buy the light strips and crocodile clips** ([BOM.md](BOM.md)), and prepare the strip pieces (see [KIT.md](KIT.md#assistant-prep)).
- **Ask the Club Manager to send families the [student page](students.md) link.** Only the Club Manager contacts families (safeguarding rules), so don't email them yourself. Ask them to mention that students don't need their own micro:bit (everything works in the simulator at home), and that there are no logins: students carry on at home with a Share link, scanned as a QR code or copied onto paper ([Keeping your projects](../saving.md)).
- Click through every week's links on the club laptops. MakeCode sometimes renames or moves tutorials.
- Brief the assistants: send them this guide and the student page.

## Before each class
Set up the laptops before students arrive. They're the school's, and live in the charging trolley, which can't come to the tables, so a laptop that runs out in class can't go back in.
1. **Check each laptop's battery.** If one is low, leave it in the trolley to charge and take another.
2. **Log in** and open this week's page in Chrome or Edge.
3. **Put the club's USB-C laptop chargers out** (once we have them: see [CUPBOARD.md](../../CUPBOARD.md#to-buy-for-the-club)), ready for any laptop that runs low during class.

# Week by week, for assistants
- **Week 1: demos as they arrive.** In the one-off micro:bit class in December 2026, showing off the Techno:bit band, the OLED screen and the light strips got students excited. (Techno:bit is written in real MicroPython, which can mix sounds; blocks are stuck with one sound at a time. Week 5's tracker comes back to that.) So have them running as students come in, and give a 2-minute show once most have arrived: what micro:bits can do, and "by the end of this course you'll be able to do some of this". The [Techno:bit](https://github.com/mtg101/Techno-bit) band needs several micro:bits: run it from Kuro's own, or before the class ones are handed out. The breadboard with the OLED and light strips is Kuro's, from [Python Hackers](../2%20-%20Microbits%20-%20Python%20Hackers/README.md). Then everyone starts the tour. Students who came to that one-off class go straight to "Invent a machine" or the games at the bottom (the page's "Been here before?" line). Fast students will finish the tour: the "More games to try" list at the bottom is there for them (Hot Potato gets passed round and Step Counter goes in a sock, so battery packs on, and "pass it gently"). Get every student to download *something* today.
- **Week 2 (pairs):** give each pair a radio group number on a sticky note first. Messages going missing, or strangers' messages appearing, is always the group number. As each pair gets to the strip, show them the three clips, on the pins of the strip's cable: **pin 0** to **yellow** (data), **3V** to **red**, **GND** to **black**; white isn't used (the same circuit as in [christmas_lights.md](christmas_lights.md#wiring-it-up)). Brightness 40 or less, and whole-strip flashes slower than about 3 a second. Fruit: one banana and two easy peelers per pair, bought the day before (see [BOM.md](BOM.md)); students hold the GND one. The clips bite the skin (a pinched-up fold of orange peel, or banana peel near the stalk); nothing goes into the fruit. **Speaker and headphones (optional):** bring Kuro's speaker (it has an aux socket and a lead with a plug on each end: plug one end into the speaker, and students clip onto the other) and a box of the club's wired headphones. Pin 0 goes to the plug's tip and GND to the part nearest the cable; on headsets with a microphone, GND is the next part along. The strip must be unclipped first (it's on pin 0 too). Remind students to hold headphones away from their ears for the first try. Wipe the headphones before they go back in the box. **Fast pairs:** the page ends with "More with clips" (a human chain, testing what conducts) and "More with radio" (Morse code, a guard alarm, a spy sensor, steering a light by tilting), so nobody runs out. Have a soft pencil (2B or darker) and some paper on hand for the pencil line.
- **Week 3:** this is students' first typed language, so go slowly at the start. The quick win rebuilds Week 1's dice and flips it: make sure everyone gets that flipping doesn't change the program, only how it's shown ("like a clock with hands and a digital clock: the same time, shown two ways"). Then **Reading your first Python** goes through the three lines against the blocks: check each pair can say which line is which block, that the word before the dot is the drawer (`basic.` is Basic), and why the order looks back to front. The "why type?" question is Week 4's: today is what typing *is*. Then it's typing. MakeCode's switch shows **Blocks | JavaScript** until someone on that laptop picks **Python** from the arrow ▾ beside it; after that, the browser remembers and it shows **Blocks | Python**. So expect both: a student who sees `{ }` and `;` is in JavaScript. After the bug hunt, **variables, by typing** (a hungry pet): `=` means "put in the box", not "equals"; quotes make words (a string), no quotes a number; and `global food`, which students try deleting to see what breaks. Then **guess the Python**: six small block programs (a forever loop, a variable, if/else, repeat, radio, then their own), each built, guessed, flipped and changed by typing. It doesn't need last week's projects (no accounts, shared laptops). The guessing is the point: ask "what do you think it'll say?" before they flip. Expect `global` to puzzle people even so: it means the variable inside the `def` is the same box as the one outside. Students who get it quickly go on to **Challenges: Python first** (seven, getting harder: a thermometer, both buttons, a rocket countdown with `for`, their own `def celebrate()`, a stopwatch, higher or lower, then Week 2's radio typed in Python), which start in Python and only flip to Blocks at the end. Nobody's expected to finish them all. Typing is new and slow for some: that's fine. Expect lots of indentation errors, and treat them as the lesson: "Python uses the spaces to know what's inside what".
- **Week 4 (pairs):** the point is for students to *feel* the difference, not to be told. Make sure each pair swaps who does Blocks and who does Python for each job. The page starts with **what's a list** (square brackets, numbered from 0, `len`): check every pair has tried `answers[3]` on a 3-item list and seen why it fails before the 8-ball, as the `- 1` in `randint(0, len(answers) - 1)` depends on it. Each job has its own steps for both sides. Job 2 (twice as fast) is the one copy-and-paste is allowed for: both partners paste the same Python, then one flips to Blocks. There are nine jobs (Job 6, renaming a variable, is one Blocks may win: say so, it's the point). Nobody does them all: the 8-ball plus a few jobs, then loops and lists, is a good hour. **Read the code** is five short programs to predict on paper before typing; the answers are 10; 0, 1, 2; fish; 10; 25. Job 8's bugs are `randint(0, 5)` (should be 1 to 6) and button **B** where it should be **A**; its debugging trick (`serial.write_value` and **Show data** under the simulator) shows every roll, 0s included. Quick pairs go on to **Challenges: lists and loops** (seven, getting harder: an excuse machine, decide for me, pictures at your speed, a tune with rhythm, edge runner, fill it up, their own job), so nobody runs out. **Watch your code run, step by step** is MakeCode's debugger (the bug button under the simulator): a red-dot breakpoint, **Step over**, **Step into**, and the **Variables** panel. It's the one place in the course students can pause code and look inside, so make sure every pair tries it, ideally on Job 8's dice. Week 5 builds on it: python.microbit.org has no debugger, so there it's `print`. Finish with the "when would you still use Blocks?" chat, table by table: there's no wrong answer.
- **Week 5:** python.microbit.org, no blocks, on your own. After the quick win, make sure everyone has found their way round the editor (it's on the page, with a numbered picture of it): **Reference** on the left (drag examples into the code), **API** beside it (everything in each module, good for exploring: "find three things you didn't know it could do"), the simulator and its **sensor** sliders on the right, and the popup after typing a dot. Then **Things only real Python can do**, a few minutes of one-liners before the 8-ball: ready-made animations, pictures with brightness, `2 ** 100`, backwards words, and a dictionary as a stretch. The point is "this is more than MakeCode": let them play, then move on. After the 8-ball, **when it goes wrong** brings in debugging. It starts with why: blocks only click in where they fit, so typing brings bugs that blocks never had, and there are two kinds (an error, or the wrong answer). Then the error the micro:bit scrolls (look at the line number), and `print` to the **serial** panel (in the simulator, or **Show serial** after sending to a real one). Push `print` hard whenever someone says "it doesn't work": "what's in that variable? Print it." Then **logging**: a V2 writes temperature and light to a table every 10 seconds, on battery, and students open **MY_DATA** on the MICROBIT drive for the table and graph. Let a few leave theirs round the room and come back to it. There's more on the page than anyone will finish: talking, the 8-ball, singing, the light strip with their first function of their own (`fill`: ask "what would you call a function that does *this*?"), and the techno tracker. **Make your own techno track** is the creative one: students who'd rather make music than code can spend a good chunk of the hour in the [Techno:bit tracker](https://mtg101.github.io/Techno-bit/tracker/), and that's fine. The point is making music on the web page and hearing it on their own micro:bit; how it works (the song is text that a Python program reads) is a bonus for the curious. Do point out that the player is only possible in real MicroPython: blocks can't mix sounds, so they're stuck with one at a time, while the tracker plays 4 tracks at once. The page opens with a tune ready to play (**New** starts an empty one). **Send to micro:bit** sends the song straight to a plugged-in micro:bit V2 in Chrome or Edge, like MakeCode's pairing. If it won't connect, close the student's MakeCode or python.microbit.org tab (only one page can use the micro:bit at a time); in any other browser, **Download .hex** and copy the file onto the MICROBIT drive. The micro:bit's speaker is quiet, and speech is quiet and robotic: hold the micro:bit near your ear. Quick coders go on to **Challenges: more Python** (six, getting harder: a talking thermometer with `str()`, a tilt theremin, a counting robot, a talking maths quiz, a sound meter on the strip with their first `return`, and a choose-your-path talking story), so nobody runs out while others are still on the tracker. One strip between two neighbours (we have 7): three clips as in Week 2, and `twinkle` needs `import random` at the top.
- **Week 6 (pairs): the radio treasure hunt.** Build and test in the classroom first (beacon, detector, levels, smoothing): nobody leaves until their detector's level goes up and down as they walk to and from their own beacon. Give each pair its own group number, as in Week 2; for the hunt, two pairs team up and each sets its detector to the other pair's number. The simulator can't show distance: test on real micro:bits, battery packs on. **Challenges: more radio** (seven, getting harder: which way is it, signal bars, a secret word, warmer/colder out loud, a beacon that knows it's found, measuring like a scientist, two treasures) are for while the other pair hides, after the hunt, or early finishers. After them come two short pieces on how software is really made. **Tests that check your code for you**: the level maths goes in a function, `level_for(strength)`, with `assert` tests underneath; students break it on purpose to see a test catch it. The point is why tests matter: a bug you fixed can quietly come back, and tests catch it. Answers: `level_for(-73)` is 4, and changing `min(9` to `min(8` fails the `-46` test first. **How real programmers work** lists the habits they've already used (small steps, pairs, debugging, tests, names, comments, docs, rubber duck debugging, keeping versions): worth a 2-minute chat at the end if there's time, as a send-off.
  - **Where:** we have most of the second floor (the one the school's signs call "floor 2"). Students stay on that floor, don't cross the bridge over the entrance (those rooms are used by other clubs), and only go into the rooms we've said are ours. Agree the rooms before class, and say them out loud before the hunt starts.
  - **Assistants:** spread out over the rooms in use, so every hunting pair is near an assistant; one stays in the classroom. Partners stay together. Walk, no running. Beacons go where they can be seen if you look (not in bags, cupboards or anything that closes, nowhere to climb).
  - **Call time** 10 minutes before the end, so everyone is back with both micro:bits, and check nothing is still hidden. The radio goes through walls, so a beacon in the next room still shows a level: that's part of the fun.
  - Mention [christmas_lights.md](christmas_lights.md) to anyone getting a micro:bit as a present.

## The Week 6 detector, finished
For an assistant to check against, or for a pair who got lost putting the pieces together:

```python
from microbit import *
import radio
import music

radio.on()
radio.config(group=7)   # the number of the beacon you're hunting

readings = []
while True:
    details = radio.receive_full()
    if details:
        message, strength, time = details
        readings.append(strength)
        if len(readings) > 5:
            readings.pop(0)
        strength = sum(readings) // len(readings)
        level = (strength + 100) // 6
        level = min(9, max(0, level))
        display.show(level)
        music.pitch(200 + level * 100, 50)
    sleep(50)
```

## Two kinds of "Python", and why that's OK
MakeCode's Python (Weeks 3 and 4) is a special version that maps exactly onto blocks (`basic.show_string("Hi")`). The official micro:bit Python editor (Weeks 5 and 6) uses MicroPython, which is closer to the Python you'd use on a laptop (`display.scroll("Hi")`). The shape is the same (indentation, `if`, `for`, variables, functions); only the names differ. That's a useful lesson in itself: **different libraries name things differently, and you can look them up.**

## Saving work: no logins
**No accounts, no logins** (decided 13 December 2026): nobody signs in to MakeCode on the club's laptops, and we don't ask families to set up Microsoft or Google accounts. The full guide, for students and families: [Keeping your projects](../saving.md).
- **Nobody needs last week's project:** each week is its own small project. MakeCode saves in that laptop's browser: don't rely on it.
- **Share is how students carry on at home, so make time for it at the end of every class:** click **Share**, then **Share Project**. MakeCode shows a short link (like `makecode.com/_AbC123`) and a **QR code**: scan the QR code with a phone (a family's at pickup works too), or copy the link onto paper. It opens in MakeCode at home, no account needed. It's the "Before you go" step on every handout.
- **python.microbit.org (Weeks 5 and 6)** has no share links: **Save** downloads a file to that laptop. Everything on those pages can be typed in again at home, so students only need to copy their own changes onto paper.
- **The Techno:bit tracker (Week 5)** has its own **Share…**: a QR code with the whole song inside the link (nothing uploaded). A phone scans it, plays the song, and sends the link on to a home computer. The links are too long for paper, so at the end of class, students who made a song scan it with a family member's phone at pickup (or their own). Step by step: [saving.md](../saving.md#songs-from-the-technobit-tracker).

# A note on words
Two small habits that save awkward moments (the same as in the [Intro Scratch Course](../../Intro%20Scratch%20Course/teacher_guide.md#a-note-on-words)):
- **Say "they" when talking about a student**, or just use their name. It's easy to guess wrong from hair or clothes, and "they" is never wrong.
- **Say "your family" rather than "your mum and dad"** or "your parents". Students get picked up by grandparents, one parent, carers, older brothers and sisters, or live in two homes. "Your family" fits all of them.

These are habits, not rules to get told off about. If "ask your mum" slips out, don't worry, just carry on.

# At the end of the course
- Students who want their own micro:bit: links on the [student page](students.md#want-to-keep-going-at-home). They can carry on in the simulator for free without one.
- Students getting a micro:bit as a present: point them at [christmas_lights.md](christmas_lights.md). They'll have started it in Weeks 2 and 5.
