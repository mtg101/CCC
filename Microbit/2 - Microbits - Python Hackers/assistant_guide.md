# micro:bits: Python Hackers: Assistant's Guide
For the teacher and assistants: how each class runs, helping with circuits and Python, and notes week by week. Back to the [course summary](README.md) · The [student page](students.md)

## Why it's built like this
Blocks to Python already did radio and MicroPython, so this course doesn't teach them again: it uses them. It moves fast (students raced through the tutorials in the one-off micro:bit class we ran in December 2026), so Week 1 covers lights, buttons and a knob together, and Week 2 adds a screen, a distance sensor and a game controller.

The name means **hacking** in both senses: hacking hardware to make it do cool things (every week), and how remotes, locks, radios and servers get hacked (Weeks 3 to 6), always with the rule that you only break into your own things or ones you've been asked to test.

Week 3 is hacking remote controls with infrared: reading their codes, then recording and replaying them, which is the bridge into security. Then **security** for three weeks: safes, a lock-picking demo, and a card-reader door with a burglar alarm and an audit trail (Week 4), radio attacks and defences plus secret codes and encryption (Week 5), then red team against blue team (Week 6). The students are quick, so each security week is packed, with more than anyone can finish. Security gives every circuit a reason to exist, makes testing a game ("can you get past it?"), and teaches things students need anyway: audit logs, long passwords and a family password, spotting phishing, and the law and ethics of breaking in.

Reshaped on 13 December 2026. Left out on purpose: **humidity and soil sensors** (fun, but off the theme), **servos** (they can make the micro:bit restart, and their own batteries are a lot of wiring for a lifting sign: they're for [Python Robotics](../3%20-%20Microbits%20-%20Python%20Robotics/README.md)), and **a camera at the door** in Week 4 (real security systems photograph people as they swipe; we never take or keep photos of students, and the page says so).

Every page has a wiring diagram for each of its circuits. The big ones (the game controller, the remote control circuit, the card reader and the alarmed door) are drawn step by step, a few wires at a time: in each step the wires already in are faded and the new ones glow, so pairs check only the glowing ones. Some ideas get a picture too (an echo, a replay attack, Alice, Bob and Eve). The finished diagrams are all in Week 6's parts table.

## Which Python
- **MakeCode Python, all six weeks.** It has a simulator, and its extensions (**SSD1306_OLED** for the screen, **sonar** for the distance sensor, **MFRC522** for the card reader, **makerbit-ir-receiver** and **makerbit-ir-transmitter** for infrared, **neopixel** for the strip) work in Python. Every new project needs its extensions added again: the most common "it doesn't know `OLED`" problem. Anyone stuck can flip to **Blocks** to see their code as blocks.
- Students met MicroPython at the end of Blocks to Python. It can drive all these parts too, but the screen and distance sensor need extra files or fiddly timing code, so it's a challenge for home, not a class.
- **If MakeCode writes a name a bit differently from the handout, trust MakeCode.** It updates its Python now and then. Typing a dot after `pins`, `OLED`, `MFRC522` or `radio` shows the choices.

## How every class works
Built on [the Scratch 2026-11 learnings](../../Scratch%202026-11/learnings.md):

| Time | What | Notes |
|---|---|---|
| As each pair arrives | **Welcome + Start here** | "Grab your kit box and a micro:bit, open this week's page (short link on the TV), and build the Start here step." 30 seconds, no big intro. |
| First 10–15 minutes | **Everyone gets a win** | The Start here step is a small circuit and a few lines of Python. Assistants go round checking wiring hole by hole. |
| Most of the hour | **Today, then More** | Pairs work through the week's **Today** list in order: each step opens its own page (in [tutorials/](tutorials/)), with its wiring and code. When something works, ask a "change it" question before they move on. Then **More**: each week's challenges page, with quick changes, seven challenges getting harder, then **More to try**: seven more, in no order, some using the micro:bit's own sensors and some with another pair by radio. (Week 6 is the vault project instead.) More than anyone can finish, on purpose: wiring is slow for some pairs and quick for others, and fast pairs should never run out. |
| Last 5 minutes | **Pack up, show your family** | Every part back in the box (count the LEDs!). Encourage students to show their family at pickup. No show and tell to the class. |

**In pairs:** one builds, one types, then swap each step. Watch for one person doing everything.

**Trickle-in friendly:** pairs arrive over the first 10 minutes or more, so there's no big intro. Every page has the full wiring for its own circuits, so a pair who missed last week starts at this week's Start here step like everyone else. A latecomer joins a pair as a three, or pairs with another latecomer.

**No headphones:** the micro:bits beep, and that's fine.

## Every week: the "change it" questions
When a pair says "we're done", ask one of these before pointing them at the challenges:
- What happens if you change *that number*? Guess first, then try it.
- What would happen with the part on a different pin? What else would you have to change?
- What does that line do? What happens if you take it out?
- What would make it more like the real thing (a real crossing, a real alarm)?
- How would you **test** it, to be sure it works every time?

**Fast feedback:** MakeCode's simulator shows the pins switching on and off, so the code can be checked before the circuit's finished. (It can't show the screen or the sensors, so from Week 2 on, download often.)

## Helping with circuits
Most problems are one of these, roughly in this order:
1. **The LED's the wrong way round.** Long leg towards the pin. Flip it first.
2. **One hole out.** Check each leg and wire against the diagram, hole by hole. In a step-by-step build, check the glowing wires of the step they're on.
3. **The micro:bit isn't pushed all the way into the breakout.**
4. **No 0V wire** to the − line, so there's no loop.
5. **A part in the same line of five as both its legs** (an LED or resistor across a single line does nothing).
6. **Code on the wrong pin** (`P1` in the code, pin 2 on the board).

**Safety:** unplug the USB cable before changing wires. Never wire 3V straight to 0V. Nothing here gets hot or uses more than 3 V, but a short circuit can make the micro:bit restart.

Let them drive: point at the hole, don't move the wire for them.

## Debugging: circuit or code?
The habit this course teaches (Week 1's "Circuit or code?" section, and every week after) is to find out **where** the bug is before changing anything:
1. **The code:** does the simulator light the right pin? Then the code's doing what it says.
2. **The circuit:** does the part work with a tiny program you know is right (Week 1's blink, on that pin)? Then the circuit's fine.
3. **What the micro:bit sees:** `serial.write_value("name", value)`, then **Show data** under the simulator (**Device** for the real micro:bit, cable in) draws a live graph. It's the MakeCode version of the `print` they used in Blocks to Python. Week 4's log uses it too (`serial.write_line`).

When a pair says "it doesn't work", ask "circuit or code? How could you find out?" before you look at anything yourself. Week 4 adds **test tables** (to the end of the course): write down what it should do, test every row, and run them all again after any change.

## Security, safely
- **The rule, every week from Week 3:** only break into your own things, or ones you've been asked to test. Say it out loud at the start of Weeks 3, 4, 5 and 6 (Week 3: never the classroom TV or projector). Breaking into computers without permission is a crime in the UK (the Computer Misuse Act), even "just to see".
- **The lock picks stay with the teacher,** in the club's kit, never in the students' boxes. Students only touch the see-through practice locks, and only if the teacher's happy.
- **Attacks stay in the room:** only your own team's radio door (Week 5), only the vault you've been given (Week 6), and nobody touches another pair's wires or laptop.
- **Never ask a student their family password** (Week 5), or any password. If one starts telling you, stop them kindly: that's the lesson.
- **The phishing messages are made up** (Week 5): made-up companies, nobody real.

## Helping with Python
Most problems are spaces at the start of a line (indentation), a missing `:` or `)`, or a capital letter in the wrong place. MakeCode underlines the line in red: hover over it.

## Week by week, for assistants
- **Week 1:** the breadboard is new, so as each pair arrives, show them the "Your kit" section and how the holes join inside. One builds, one types, then swap. It's a full page (blink, traffic lights, crossing, colour knob) on purpose: fast pairs fly, and a pair that only reaches the crossing has still learned the breadboard, `def` and `if`. `def lights(red, amber, green, wait)` is the big idea: one function, four calls. **Circuit or code?** comes straight after the crossing: make sure every pair sees the button's 1 and 0 on the **Show data** graph, because they'll use that trick all course. The RGB LED's longest leg is −; the colour knob is maths: `1023 - knob` makes one colour go down as the other goes up.
- **Week 2:** the screen needs the **SSD1306_OLED** extension, and hammer headers on pins 19 and 20 (fitted before the course: see [KIT.md](KIT.md)). No simulator for the screen, so download after every change. A blank screen: the tick test on the page (if the tick shows, the code's running, so it's the wiring). `"Temp: " + str(...)` is the first idea: text and numbers have to be joined on purpose. Then the **distance sensor** (add **sonar**): its power comes from the screen's VCC line (i25) and its GND from the second 0V pin, so no rails yet. Hands, books and walls echo; jumpers and fluffy things often read 0, which is worth a talk ("why might a robot miss a sofa?"). The parking sensor's beep pitch is a little bit of maths. It comes **out** before the controller (the buttons need its holes): check sensors go back in the boxes gently. Then the **controller**: four buttons, each wired like Week 1's crossing; the arrow test checks every button before the game. The Etch-a-Sketch brings in x and y (y goes **down**) and `global`. Fast pairs: the challenges end with Catch, a maze and Snake, and there's a big challenge, **Conway's Game of Life** (one of the club's students loves it): a long program to type, so only for pairs who've finished everything else. The idea to talk about is "complex things from simple rules". It's the start of the [Simple Rules, Big Surprises](../../Other%20Courses/IDEAS.md#simple-rules-big-surprises) course idea.
- **Week 3:** power moves to the **+ and − lines** this week (the screen's wires move too): check every pair makes that change. The receiver's three legs push straight in; looking at the dome, OUT, GND, VCC. Add **makerbit-ir-receiver** (and later **makerbit-ir-transmitter**: both are `makerbit`). The remotes must speak **NEC**: the kit's do, many home TV remotes don't, which is a good thing to find out. Codes are hexadecimal: a quick word on counting in 16s. **An assistant's phone camera** shows the remote flashing (look, no photos). The infrared LED is wired like Week 1's LED, on pin 0; its range is short, so pairs hold their boards close. **Record and replay** is the big idea: the remote has no secret, so a copy is as good as the real thing. It sets up Week 5's radio replay attack. **The rule:** only their own and their partner's gadgets: never the classroom TV or projector.
- **Week 4:** the biggest week, on purpose: fast pairs fly, and a pair that only reaches the card reader has still cracked a safe, seen a lock picked and built an audit trail. The Start here step needs no wiring (the safe on **A** and **B**), so it suits late arrivals. Cracking a partner's safe is about **counting tries, not speed**: stop any button-bashing. The maths table is the point: length beats cleverness. **The lock-picking demo** (the teacher, 5 to 10 minutes, once most pairs have cracked a safe): the pins, the shear line, and how picking finds **one pin at a time**, like the leaky safe in challenge 2. Then the card reader (the screen and power lines stay from Week 3); add **MFRC522** (search rfid) and **SSD1306_OLED**; its pins are fixed by the extension (13 to 16); 3V only. `MFRC522.get_id()` **waits** until a card is near. Every pair writes down their cards' numbers on paper first. Then the PIR and reed switch go in (the reed switch in row i: row f's full), and a **second forever loop** watches them while the first waits for cards. **The PIR needs about 30 seconds** to settle, stays on for a few seconds, and sees the students who just armed it. **The reed switch's glass is thin.** Talk through **Why keep a log?** with each pair (the cat or a burglar, the fire register, a lost card, wiping the evidence, who reads logs, data protection, why we don't take photos, two-factor). **Fool the sensors** has safe tricks to try (move slowly, hide behind cardboard, a second magnet: borrow another pair's for a minute, or the spare kit's); the real ones (a helium balloon, a puff of smoke or canned air through a door gap) are **told, never done**: no balloons, vapes or aerosols in class. **The same tricks, online** explains SQL injection and buffer overflows with pictures, not code: "never trust what comes in". Week 2's distance sensor comes back as a challenge (a tripwire).
- **Week 5:** packed on purpose: radio spies, then secret codes. Teams of **3 pairs** (door, key fob, spy), or 2 pairs and a spare micro:bit, each team with its own **radio group** (2 to 9, on the board). Roles swap as they go down the page. Messages are 19 letters at most. The story is attack, defend, attack again: the spy **replays** the key's message (like Week 3's remote, but through walls); a secret word doesn't help; a **rolling code** beats replay, but `open1, open2…` can be guessed, and unplugging the door resets it (both are deliberate holes). Then **Alice, Bob and Eve** (the spy is Eve): the Caesar cipher uses `ord()` and `chr()` (capitals only), cracked by trying all 25 shifts or by counting letters. **End-to-end encryption**: the servers in the middle only see scramble. The paint trick (a key exchange) is worth doing out loud with the whole team before the code: draw it on the board with coloured pens. The numbers version (`mix`, with 5 and 23 public) shows the same key on both micro:bits; Eve can brute-force it because the numbers are tiny. **Spot the phish** and the **family password** are the talks: go through the six made-up messages and the signs, and encourage them to set a family password up at home (and never ask what it is).
- **Week 6:** no steps, so assistants matter most. Timings: plan 10 minutes, build about 20, attack 15, fix 10. **Read the rules out first.** Then offer the two ways to play: **red team, blue team** (pairs attack each other's vaults) or **master locksmith** (a pair designs its own lock and attacks it themselves). Not everyone wants to compete, and some students will go wild for attacking: both are fine, nobody's pushed into either, and a locksmith pair can ask for a red team later. Only swap red-team pairs with each other. Check every paper plan (one sentence, the parts, the pins, the test table) and steer pairs towards something they can finish: one way in, one defence and a log, not five layers. Watch for pin clashes (the page has a table; the card reader can't move). Then swap red-team pairs of a similar level. Help red teams write reports that are **useful** (the steps, and a fix), not boasts, and write each hole on the board as CCC-2026-001 and so on. Blue teams fix the worst hole first, then ask the red team to retest. End on the talk: CVEs, responsible disclosure, permission, and security as a job. Families try to break in at pickup. Point out where it leads next: [micro:bits: Python Robotics](../3%20-%20Microbits%20-%20Python%20Robotics/README.md).

## A note on words
The same as the other courses (see the [Intro Scratch Course](../../Intro%20Scratch%20Course/teacher_guide.md#a-note-on-words)): say **"they"** about a student, or use their name, and **"your family"** rather than "your mum and dad".

## Before the course
- **At most 12 students in a class** (safeguarding rules). In pairs, that's 6 kit boxes, plus a spare, and the assistants' demo kit (the test kit).
- **Ask the Club Manager to send families the [student page](students.md) link.** Only the Club Manager contacts families (safeguarding rules), so don't email them yourself. Mention there are no logins: students carry on at home with a Share link, scanned as a QR code or copied onto paper ([Keeping your projects](../saving.md)).
- **Buy the kit** ([BOM.md](BOM.md)) and check every kit box is complete, with hammer headers on pins 19 and 20 (see [KIT.md](KIT.md), which also has the assistant prep for each week).
- **Tell the Club Manager the course covers lock picking and hacking**, always with the permission rule, so they can mention it when they send the student page.
- Work out the pairs: students who'll get on, mixing confidence levels where you can.

## Before each class
Set up the laptops before students arrive. They're the school's, and live in the charging trolley, which can't come to the tables, so a laptop that runs out in class can't go back in.
1. **Check each laptop's battery.** If one is low, leave it in the trolley to charge and take another.
2. **Log in** and open this week's page in Chrome or Edge.
3. **Put the club's USB-C laptop chargers out** (see [CUPBOARD.md](../../CUPBOARD.md#usb-c-power-supplies)), ready for any laptop that runs low during class.
4. **The big TV is a touchscreen**, handy for showing things, but the touch only works when your laptop's screen is **mirrored** (duplicated) to it, not **extended** onto it (on Windows: **Windows key + P**, then **Duplicate**). Showing a demo on it? Mirror the screen first.
