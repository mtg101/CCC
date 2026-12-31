# Kit list: micro:bits: Blocks to Python
Back to the [course summary](README.md). What to buy: [BOM.md](BOM.md). What we bought, December 2026: [PURCHASES.md](PURCHASES.md).

Weeks 2 and 5 use the light strips and crocodile clips, and Week 2 the door sensors (bought December 2026: see [PURCHASES.md](PURCHASES.md)).

**Reusable with the club's Raspberry Pi Picos:** the crocodile clips and light strips work with a Pico too.

Numbers assume a class of **12 students** (the most safeguarding allows). We have **14 micro:bits** (all V2, each with a USB cable, battery pack and batteries: see [CUPBOARD.md](../../CUPBOARD.md)): one each for 12 students, plus 2 spares. Every item is marked **Buy** (on the [BOM](BOM.md): we bought ours in December 2026) or **Ours** (the club's, the school's or Kuro's, already here).

## Every week
Used in: every week's handout, [Week 1](week_1.md) to [Week 6](week_6.md).

| Item | How many | Notes |
|---|---|---|
| BBC micro:bit **V2** | 1 per student + 2 spare | **Ours** (another club: [micro:bit V2 Go pack](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack), £18 with its cable and battery pack, Kitronik, 13 December 2026). Week 1's tour and Week 5's speech need a V2's speaker, microphone and touch logo. All ours are V2. |
| Micro-USB **data** cable | 1 per micro:bit + spares | **Ours** (one comes with each micro:bit; another club: in the Go pack above). Charge-only cables look identical and won't download. Our 14 are all data cables (the first 11 checked 13 December 2026, the other 3 from Go packs): test any new or borrowed one before it's used. |
| Battery pack (2 × AAA, JST plug) | 1 per micro:bit | **Ours** (one comes with each micro:bit; another club: in the Go pack above). For shaking, step counting, Hot Potato and radio. |
| AAA batteries | 2 per pack + a spare set | **Ours** (they came with the micro:bits; any shop's). Rechargeables are fine. Replace them as they run flat: Week 6 runs two micro:bits per pair on batteries, so check them before then. There are no spares in the cupboard yet: who buys them is a question for the Club Manager. Switch packs off at the end of class! |
| Laptops with Chrome or Edge | 1 per student | **Ours** (the school's). Chrome/Edge lets MakeCode and python.microbit.org send straight to the micro:bit (WebUSB). The school's touchscreen laptops have tiny screens (see the [assistant's guide's checklist](assistant_guide.md#its-not-working-checklist)). |
| The classroom's big TV | 1 | **Ours** (the school's). For this week's short link (the TV page), so students can start as they arrive. It's a touchscreen, but touch only works when the laptop's screen is mirrored to it, not extended. |
| Sticky notes + marker | 1 pad | **Ours**. Radio group numbers, 11 to 17 (see the guide's [Radio group numbers](assistant_guide.md#radio-group-numbers)): two neighbours' in Week 1 (Micro Chat), each pair's in Weeks 2 and 6. Stops the class flooding each other's micro:bits. |

No headphones needed, in any week: the micro:bits beep out loud, and that's fine. (In Weeks 2 and 5 students *may* try headphones on crocodile clips: see below.)

## Week 1: demos
Used in: [Week 1](week_1.md), at the start.

| Item | How many | Notes |
|---|---|---|
| [Techno:bit](https://github.com/mtg101/Techno-bit) band | 1 set | **Ours** (Kuro's). Several micro:bits playing together. Kuro's own, or run before the class micro:bits are handed out. Without it: a strip running a rainbow and a tracker song (see the guide's [Kuro's own kit](assistant_guide.md#kuros-own-kit-and-what-to-use-without-it)). |
| Breadboard with OLED screen and light strips | 1 | **Ours** (Kuro's), from [Python Hackers](../2%20-%20Microbits%20-%20Python%20Hackers/README.md). Without it: leave it out. |
| Breadboards, each with a breakout the micro:bit plugs into (Kitronik's ordinary breakout, as in its 5609, which the pages are drawn for, but with no backing plate), with jumper wires (pin to socket for the breakout's pins, pin to pin between holes), and Python Hackers' test kit: motion sensors, knobs, colour-changing LEDs and resistors, infrared receivers (with the light strip's remote, or the robot's), tiny screens | 2 breadboards, about 2 of each part | **Ours** (the breadboards and breakouts were Kuro's spares, given to the club on 31 December 2026; the test kit is in [Python Hackers' PURCHASES](../2%20-%20Microbits%20-%20Python%20Hackers/PURCHASES.md), with its buy links). Only for the "ask if the club's kit has..." lines in More (Weeks 2 to 5). Without it: say no, and nothing else changes. |

## Week 2: Alarming! (per pair, so 6 sets for 12 students, plus a spare set)
Used in: [Week 2](week_2.md): [the touch sensor](tutorials/w2_fruit_piano.md), [the door sensor](tutorials/w2_door_alarm.md), [the remote alarm](tutorials/w2_remote_alarm.md) with the light strip, then [a pressure pad made of card and foil](tutorials/w2_door_alarm.md#step-3-make-your-own-from-foil) ([the guide](christmas_lights.md)), and [more with clips](tutorials/w2_more_with_clips.md) (the pencil, pressure pad, speaker and headphones).

| Item | Per pair | For 7 sets (6 pairs and a spare) | Notes |
|---|---|---|---|
| Light strip (NeoPixel-style, SK6812), a whole 50 cm strip of 30 lights, with a 3-pin JST lead plugged onto its input plug, the lead's wires' ends stripped for the crocodile clips to grip | 1 | 7 | **Buy** (strip and lead). Kept whole: one 30-light strip per pair (decided 22 December 2026). Powered by the micro:bit's 3V: brightness 40 or less. Clip on firmly: a loose clip shows only red. |
| Crocodile clip leads | 8 | 56 | **Buy**. 3 for the strip's JST lead (pin 1 to the green wire in the middle, 3V to red, GND to white), 2 for the sensor micro:bit (pin 1 or pin 2, and GND: the touch sensor, then the door sensors), and 3 for More (a second sensor at once, the pressure pad, the speaker). |
| Door sensor (MC-38, normally open): a reed switch sealed in a white plastic block, with two wires, and its magnet in a second block | 2 (one each) | 14 | **Buy**. For [the door sensor](tutorials/w2_door_alarm.md) that sets off [the remote alarm](tutorials/w2_remote_alarm.md): pin 2 and GND, so the strip stays on pin 1. The magnet must be close, lined up side by side. Python Hackers reuses them. |
| Optional: a speaker with an aux lead | | 1 | **Ours** (Kuro's): plug the aux lead into the speaker, and students clip onto its other plug (pin 0 and GND). |
| Optional: wired headphones | | a few | **Ours** (the club's: see [CUPBOARD.md](../../CUPBOARD.md#headphones-and-microphones)). For students who'd like to try sound on crocodile clips. Wipes, to clean them after. |
| Soft pencil (2B or darker) and paper | | a few | **Ours**. For "What conducts?": a thick pencil line conducts. Bits of foil, spoons and coins are good to test too. |
| Kitchen foil (plain: non-stick foil's coating doesn't conduct) | 2 pieces the size of a hand | a roll | **Ours** (Kuro's, bought 28 December 2026). For [the foil pressure pad](tutorials/w2_door_alarm.md#step-3-make-your-own-from-foil), a Today step: a folded piece inside each half of the card. Also the doormat pad in More. |
| A small box with a lid (a delivery box is fine) | 1 | 7 | **Ours** (from the recycling: Kuro brings them). What the door sensors guard. A book or a pencil case does too. |
| Masking tape and scissors; Blu Tack | | a roll and a pair or two between the class; a pack | **Ours** (given by Kuro, 28 December 2026). Tape for the pressure pad's foil; tape or Blu Tack to fix the real door sensor and its magnet. |
| A multimeter with a beep (continuity) setting | | 1 | **Ours**. For a foil pressure pad that won't work (the guide's [Week 2 card](assistant_guide.md) says how), and a broken lead or a flat battery in any week: [its page](multimeter.md). Touch the two probes together first: a beep means it's working. |
| Card (a cereal box or a delivery box is fine) | 1 piece, about the size of two hands | 7, and more for doormats | **Ours** (from the recycling: Kuro brings it). Folded in half for the foil pressure pad, a Today step. Also the doormat pad in More with clips: two hand-sized pieces covered in foil, kept apart by folded card. |

## Week 5: Real Python (one strip between two)
Used in: [Week 5: the light strip in Python](tutorials/w5_light_strip.md), and [four sounds at once](tutorials/w5_techno.md) (the optional headphones and speaker).

The same strips and crocodile leads as Week 2, shared between neighbours: 4 crocodile leads per strip (3 for the strip, 1 spare). No fruit. The door sensors stay in the box, for anyone trying [challenge 7](tutorials/w5_challenges.md) (a talking door alarm). Optional, for the Techno:bit tracker: Week 2's speaker and wired headphones (**Ours**), with 2 crocodile leads each, and wipes.

## Week 6: Radio Treasure Hunt (per pair)
Used in: [Week 6](week_6.md): [the beacon](tutorials/w6_beacon.md) and [the detector](tutorials/w6_detector.md).

Two micro:bits per pair (one beacon, one detector), **both with battery packs**, and a sticky note with the pair's group number. Squared paper and pencils (**Ours**), for designing the beacon's animation and writing down the detector's numbers. No strips for the hunt, but bring the bags from Week 2 (strips, crocodile leads and door sensors) for **Anything micro:bit** in More: it's the last class, so anyone can try them again. The whiteboard and a marker (**Ours**: the classroom's), for the class board of signal strengths.

### Assistant prep
- Plug a 3-pin JST lead onto each strip's **input** plug (the arrows on the strip point away from it). Kuro strips the last 1 cm of each lead's three wires beforehand. On ours, across the plug: **white** GND, **green** data in the middle, **red** power. **Don't cut the strips:** they stay whole, one 30-light strip per pair (decided 22 December 2026).
- Kuro's **wire stripper** (**Ours**; another club: [VCELINK automatic wire stripper](https://www.amazon.co.uk/dp/B0DYRT82GN), £8.99, Amazon, December 2026) strips the leads' wires (22 AWG).
- Bag each pair's set: a strip, 8 crocodile leads, and 2 door sensors with their magnets.
- Set up one strip running a rainbow, to show at the start of Week 2.

## Where to buy
Check the cupboard first, then see [BOM.md](BOM.md), or:
- Kitronik: https://kitronik.co.uk/collections/coding/microbit-and-accessories/accessories-for-the-bbc-micro-bit
- The Pi Hut: https://thepihut.com/collections/micro-bit-kits-bundles
