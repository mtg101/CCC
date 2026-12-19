# Kit list: micro:bits: Python Hackers
Back to the [course plan](README.md). What we still need to buy, with costs: [BOM.md](BOM.md) (draft).

The kit is bought before the course starts ([BOM.md](BOM.md)).

Numbers assume a class of **12 students in pairs** (the most safeguarding allows), so 6 kits on the tables plus a spare. Each kit lives in its own box, with small pots or bags for the loose parts, and **everything goes back in the box at the end of every class**.

## Every week
| Item | How many | Notes |
|---|---|---|
| BBC micro:bit **V2** | 1 per pair + 2 spare | V2 for the speaker and the touch logo. All the club's are V2. |
| Micro-USB **data** cable | 1 per micro:bit + spares | Charge-only cables look identical and won't download. Test them before Week 1. |
| Battery pack (2 × AAA) and batteries | 1 per pair | For Week 5's key fobs and Week 6's vaults, away from the laptop. (Test the distance sensor on batteries before the course: see the BOM.) |
| Laptops with Chrome or Edge | 1 per pair (2 is better) | One builds, one codes. Chrome/Edge download straight to the micro:bit (WebUSB). |
| Projector or big screen | 1 | For this week's short link and the wiring diagram. |
| **The classroom TV's own remote** | 1 | Week 3's class demo: hack the TV. Ask the school where it's kept. |
| **Kit box** (one per pair, plus a spare) | 7, plus the assistants' demo kit (the test kit) | See below. |

## In each kit box
| Item | How many | First used |
|---|---|---|
| Kitronik 5609 prototyping system (breakout and breadboard on one base), with **hammer headers on pins 19 and 20** | 1 | Week 1 (pins 19 and 20 in Week 2) |
| Jumper wires, **female-to-male** (10 in the 5609 box, plus spares): from the breakout's pins (male) to the breadboard | 10 or more (Week 4's door alarm takes 10) | Week 1 |
| Bag of breadboard wires (pre-cut, lie flat): for short joins on the breadboard | about 100, a share of the big box (8 kits, with the demo kit) | Week 1 |
| Red, yellow (amber) and green LEDs | 2 of each | Week 1 |
| 220 Ω resistors (red, red, brown), for the LEDs | 6 | Week 1 |
| Tall buttons (tactile switches) | 4 | Week 1 (all 4 in Week 2) |
| Knob (10K potentiometer) | 1 | Week 1 |
| RGB LED (common cathode, diffused) | 1 | Week 1 |
| OLED screen, 128 × 64, I2C | 1 | Week 2 |
| Ultrasonic distance sensor (3 V) | 1 | Week 2 (how far away, a parking sensor); Week 4's tripwire challenge, Week 6 |
| Mini PIR motion sensor | 1 | Week 4 |
| Reed switch and a magnet | 1 of each | Week 4 |
| Infrared receiver (TSOP38238), an infrared LED, and a small infrared remote (NEC), with its battery | 1 of each | Week 3 |
| Card reader (Joy-it RC522), with its card and key fob | 1 | Week 4 |
| A slip of paper for the remote's codes and the cards' numbers | 1 | Week 3 |

## For the class
| Item | How many | Notes |
|---|---|---|
| See-through practice locks and lock picks | 1 set | Week 4's demo, by the teacher. Kuro's own (other clubs: [BOM](BOM.md#8-the-lock-picking-demo)). **The picks stay with the teacher,** never in the kit boxes. Students only touch the see-through locks, if the teacher says so. |
| Paper and pens | plenty | Test tables (Weeks 4 to 6), the safe-cracking tally (Week 4), vulnerability reports (Week 6). |
| The whiteboard | 1 | Week 6: each hole found gets a number (CCC-2026-001, and so on). |

## From Blocks to Python's kit
| Item | Per pair | Notes |
|---|---|---|
| Light strip (from Blocks to Python: 30 lights, or a 10-light piece once they're cut, with its converter and 3 male-to-male jumper wires) | 1 or 2 for the class | A flashing alarm light for any Week 6 vault that wants one. The jumper wires' other ends push straight into the breadboard (yellow = data, red = power, black = GND, white not used). See [Blocks to Python's KIT.md](../1%20-%20Microbits%20-%20Blocks%20to%20Python/KIT.md). |

## Assistant prep
- **Before Week 1:** fit hammer headers to pins 19 and 20 on every breakout, with the jig. Bent or snapped one? Snap a new pair off the header strip: the pack has plenty spare. Check every LED lights, and every button clicks.
- **Before Week 1, too:** split the big box of breadboard wires into a small bag per kit, a mix of every length.
- **Every week:** count the parts back into each box at the end. Top up LEDs, resistors and buttons from the spares.
- **Before Week 2:** check every screen's pin labels. If any are in a different order from the diagram (GND, VCC, SCL, SDA), mark them, and tell those pairs. Check every distance sensor's labels too (VCC, TRIG, ECHO, GND), and that each one reads a distance (the "How far away?" code).
- **Before Week 3:** check every infrared remote has a battery and shows its codes (the Start here step's code), and every receiver's legs are straight.
- **Before Week 4:** check each sensor's pin labels against the diagrams the same way, and that every reed switch's glass is whole. Bring the see-through locks and picks, and practise the demo (5 to 10 minutes: the pins, the shear line, picking one pin at a time).
- **Before Week 4, too:** check every card reader reads its card (the "What's my card's number?" code), and label each kit's cards with a number on a sticker, so they go back in the right box.
- **Before Week 5:** split the class into teams of 3 pairs (2 pairs plus a spare micro:bit works too), and give each team its own radio group number (2 to 9). Write them on the board.
- **Before Week 6:** have an idea which pairs could swap vaults (similar levels attack each other), knowing some pairs will choose to be locksmiths instead, and leave room on the board for the hole numbers.
