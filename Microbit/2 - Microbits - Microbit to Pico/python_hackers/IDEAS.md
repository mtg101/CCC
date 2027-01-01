# Ideas for extras: micro:bits: Python Hackers
> **Parked (1 January 2027): not kept up to date.** This is Python Hackers' page as it stood when the course became [micro:bit to Pico](../README.md). Its Weeks 1 and 2 carried on there, with their own [guide](../assistant_guide.md), [KIT](../KIT.md), [BOM](../BOM.md) and [device tests](../device_tests.md); the rest is [parked](README.md). Nothing here is to be bought.

Back to the [course summary](../README.md) · The [shopping list (BOM)](BOM.md) · The to-dos: [PLAN](../../../PLAN.md#microbit-2-microbit-to-pico)

Things the course could add if there's a little extra budget, or none at all (collected 28 December 2026). **Ideas only: nothing here is decided, bought or tested**, and the prices are rough guesses, not checked. (The pictures of how the course's ideas work are somewhere else: the [ideas folder](../ideas/).)

**Before an idea becomes part of the course:**
- **Try it on the test kit first**, like every other part.
- **Give it a step in a week's Today list:** everything we buy is used in the core course. An idea that costs nothing can go in **More**.
- **Put what it needs on the [BOM](BOM.md) and [KIT](KIT.md)**, with a link to buy it. Extras beyond the course go in the BOM's **best** option.
- **Anything with pins says "header fitted":** no soldering, ever.

## Free: new things from kit we're already buying
| Idea | Week | What it needs |
|---|---|---|
| **An invisible tripwire:** the infrared LED and receiver pointing at each other across a doorway. Break the beam and the alarm goes off; then work out how to get past it | [6](week_6.md) | Week 5's infrared LED and receiver |
| **Drive the robot with the light strip's remote:** the robot has its own infrared receiver, so any remote can be its controller, and another pair's remote can hijack it | [5](week_5.md) | The robot and a remote |
| **Bring an old remote from home:** more remotes to read, each with its own codes | [5](week_5.md) | Ask the Club Manager to send the request: only the Club Manager contacts families |
| **Homemade sensors:** foil door contacts and foil-and-card pressure pads; build one, then hack it (Kuro, 21 December 2026) | [6](week_6.md) | Kitchen foil, card and tape |

## Seriously cheap: 7 of each, one per kit
| Idea | Week | About | Notes |
|---|---|---|---|
| **A clicky dial for the safe:** a rotary encoder module. Left to 3, right to 7, like a real safe, in place of pressing buttons | [6](week_6.md) | £1 each | The best fit: the course already has a safe to crack. Needs 3 pins and a little code to count the clicks |
| **A pressure mat:** two pieces of foil kept apart by a card frame with a hole in the middle, so they touch when it's pressed. Lift the treasure and the alarm sounds | [6](week_6.md) | Free: foil and card | On or off, like the door sensor. A sheet of Velostat between the foil would give a number that changes with the pressure (`read_analog`, like the knob), but £30 for 5 sheets was all Amazon had: too dear, so the sensors that go in first are kitchen foil (decided 28 December 2026) |
| **A squeeze sensor, from Velostat:** a square of the pressure-sensitive sheet between the mat's two pieces of foil. Press harder and the number climbs: a strength meter on the screen, an alarm that knows a cat from a burglar, a robot's bumper | [6](week_6.md) | £4.90 for one sheet, enough for every kit: [The Pi Hut's Velostat sheet](https://thepihut.com/products/pressure-sensitive-conductive-sheet-velostat-linqstat) (Adafruit 1361, 28 cm × 28 cm), **sold out on 28 December 2026** (Kuro asked to be told when it's back) | Back on the list at this price (28 December 2026), not bought or tested. One sheet cuts into about 25 squares of 5 cm. Needs a 10 kΩ resistor beside it (the club's resistor box has them) and `read_analog`, like the knob: new to the micro:bit, so it fits the breadboard rule. Nothing sharp, no glass. To try first: does a small square give a steady number? |
| **Paper cipher wheels:** a Caesar wheel each, two card discs on a split pin, to take home | [6](week_6.md) | £2 for 100 split pins, plus printing | Nothing electronic: goes home with the student |
| **Invisible ink pens** with a UV light in the cap: secret messages | [6](week_6.md) | £6 for a pack of 12 to 14 | Check the light is a safe, low-power one before buying |
| **A four-digit number display** (TM1637 module): a countdown for the alarm | [6](week_6.md) | £1.50 each | The weakest of these: the screen can already do it, and it needs a small driver written |

## One-offs: pairs take turns, or a demo
| Idea | Week | About | Notes |
|---|---|---|---|
| **More gadgets with infrared remotes**, on a shared gadget table: a wall-climbing car, a night light, a sunset lamp, a 3D illusion lamp, a disco ball light, fairy lights | [5](week_5.md) | £57 for 5 | Costed already, as the [BOM's best option](BOM.md#9-more-gadgets-to-hack-the-best-option-only). Real things, not bare remotes, so students see their builds changing them. Infrared, not radio or an app; a disco light must work without strobing; the car may not speak NEC |
| **A multimeter or two:** measure a battery, read a resistor, find the broken wire | Any | Free for the first: Kuro's giving the club his old one (28 December 2026). £8 to £10 for another | A club tool, with the resistor box in the [cupboard](../../../CUPBOARD.md) |
| **A USB logic analyser** on the teacher's laptop, shown on the TV: a remote's flashes drawn as a picture, live | [5](week_5.md) | £8 to £10 | Needs free software installed, so the teacher's own laptop, not the school's |

## More with the robots
Nearly all free: the robots, paper and tape are already on the BOM, and the classrooms have felt tips.

| Idea | Week | What it needs |
|---|---|---|
| **Draw with a pen:** tape a felt tip on the back, and the square appears on the paper. Students see at once whether the code is right | [3](week_3.md) | A felt tip, tape and lining paper |
| **Chase a torch:** the robot's two light sensors make it follow a light | [3](week_3.md) or [4](week_4.md) | A few small torches (about £1 each), or a phone's |
| **Sumo:** a ring of black tape. The line sensors keep the robot in, while it pushes a paper cup (or the other robot) out | [4](week_4.md) | Black tape and paper cups |
| **Bulldozer:** a card scoop on the front, and ping-pong balls to clear from a zone | [3](week_3.md) or [4](week_4.md) | Card, and ping-pong balls (about £3 a pack) |
| **Guard robot:** it patrols a line and radios the alarm when its distance sensor sees someone | [6](week_6.md) | Nothing new |
| **Headlights as signals:** police lights and indicators, with the coloured lights it already has | [3](week_3.md) | Nothing new |

## More with the screens
All free: code only, on the screen every kit has from Week 2.

| Idea | Week |
|---|---|
| **See the remote's code:** the infrared flashes drawn as bars | [5](week_5.md) |
| **Secret messenger:** radio messages between pairs' screens, for Alice, Bob and Eve | [6](week_6.md) |
| **A live graph** of the knob or a sensor | [2](../week_2.md) |
| **A password screen** showing stars, and the safe's dial position | [6](week_6.md) |
| **Pong with the knob:** a game that isn't about pressing fast | [2](../week_2.md) |

## Also work in Blocks to Python
[Blocks to Python](../../1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md) has no breadboards in its main steps: everything joins on with crocodile clips. (Since 30 December 2026, More in Weeks 2 to 5 has a breadboard stretch each, on two breadboards Kuro gave the club, when the parts are out.) So the ideas that fit it are the ones a crocodile clip can grip, or that need no wiring at all (noted 28 December 2026). That course is planned and ready to run, so each of these is new work there, with its own test. **The first two are going in** (decided 28 December 2026: the foil sensors, basically free, and the pressure mat, to go with the door sensors): it's the next thing to do, in [PLAN](../../../PLAN.md#microbit-1-blocks-to-python). The others: we'll see.

| Idea | Where it could go | Why it fits |
|---|---|---|
| **Homemade foil sensors:** a foil door contact or a foil-and-card pressure pad, a crocodile clip on each piece of foil | **In, 29 December 2026:** a Today step in Week 2's remote alarm, the pressure pad, [make your own from foil](../../1%20-%20Microbits%20-%20Blocks%20to%20Python/tutorials/w2_door_alarm.md#step-3-make-your-own-from-foil) | The same clips and the same blocks as the door sensor: a pin that's joined to GND or not |
| **A pressure mat** (foil, with a card frame keeping the two pieces apart) | Week 2, with the door alarm | Clips on, and works like the door sensor: stepped on or not. Free. Already there as a More: Week 2's [More with clips](../../1%20-%20Microbits%20-%20Blocks%20to%20Python/tutorials/w2_more_with_clips.md) has a card-and-foil pressure pad (found 28 December 2026), and since 29 December 2026 it can set off Week 2's remote alarm |
| **A squeeze sensor, from Velostat**, if the club has some | Week 2's More with clips | The pad with a square of Velostat between its foils, on **analog read pin**. Borrowed from this course's kit, not bought for that one. To try: the 10 kΩ resistor it needs, held between two clips |
| **Paper cipher wheels** | Week 6, with the radio messages, or as a take-home | No kit at all |
| **A multimeter** | Any week, at an assistant's table | A club tool, not part of a kit. Kuro's giving the club his old one (28 December 2026) |

**Not for Blocks to Python:** anything that needs a breadboard. The dial for the safe, the number display, the screens and the infrared parts have thin legs or pins set close together, which crocodile clips short out. They stay in Python Hackers, with the robots the students code themselves.

## Leave out: against the club's rules
- **Fingerprint readers:** students' fingerprints, the same worry as a camera at the door.
- **Lasers:** eyes.
- **Tilt switches, buzzers, touch pads and microphones:** the micro:bit already has them, and breadboard courses wire up something new.
- **Servos, joysticks, keypads and card readers:** already [ruled out on the BOM](BOM.md#ruled-out-and-why).
- **Bare LED rings, and small modules sold without their pins fitted:** they need soldering.
- **Anything mains powered, made of glass, or with loose small magnets.**

## First picks
If there's about £15 to spend: the 7 dials for the safe, split pins and the invisible ink pens (about £15 in all). A multimeter was on this list at about £10: Kuro's giving the club his old one. And the free ones with the most to see: the tripwire, the robot drawing with a pen, and the remote's code on the screen.
