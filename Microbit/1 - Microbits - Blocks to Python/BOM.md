# Shopping list (BOM): micro:bits: Blocks to Python

**Short link to this page: [mtg101.github.io/CCC/mb-btp-bom](https://mtg101.github.io/CCC/mb-btp-bom)** ([TV version](https://mtg101.github.io/CCC/mb-btp-bom/tv))

## At a glance: what it costs
**For us: nothing left to buy but about £4 of fruit each time the course runs.** Everything else was bought in December 2026 (the door sensors on 21 December) (what it cost: [PURCHASES.md](PURCHASES.md)).

**For another club: about £101, bought once, plus the fruit**, for a class of 12: light strips £43.89 (with postage), JST leads £11.99, crocodile leads £21.60 and door sensors £23.96 (we bought 4 packs, 20 sensors: a class needs 14, so another club could buy 3 packs and save £6). Kuro strips the leads' wires once, before the course, with his own wire stripper (on the [kit list](KIT.md)).

Not on it, because we have them: **a micro:bit for each student, plus 2 spares** (14, each with a USB cable and battery pack). They're on the [kit list](KIT.md), with a link for a club that needs to buy them.

## Click to buy
**The Pi Hut: £43.89 for the light strips** (with £3.99 postage)
- [ ] **Light strips** (one per pair, plus a spare): 7 × [M5Stack SK6812 strip, 50 cm, 30 lights](https://thepihut.com/products/m5stack-digital-rgb-led-weatherproof-strip-sk6812), £39.90

**Amazon: £35.95 for the strips' plugs and the door sensors**
- [ ] **JST leads** (plug onto each strip, for the crocodile clips to grip): 1 × [3-pin JST leads, 10 pairs](https://www.amazon.co.uk/dp/B01DC0KIT2), £11.99
- [ ] **Door sensors** (one each, for Week 2's door alarm; Python Hackers reuses them): 4 × [Hailege MC-38 magnetic door switch, normally open, 5 pairs](https://www.amazon.co.uk/dp/B07Z63MFYC), £23.96

**Kitronik: £21.60 for the crocodile leads** (free postage)
- [ ] **Crocodile leads** (8 per pair, for the strip, the fruit piano and the door sensors): 6 × [Kitronik 2485 crocodile leads, 150 mm, pack of 10](https://kitronik.co.uk/products/2485-crocodile-leads-10pk-alligator-clips-with-150mm-leads), £21.60

**Any supermarket: about £4 of fruit, the day before Week 2, each time**
- [ ] **Bananas** (one per pair, for the fruit piano): 7 × [loose bananas](https://www.tesco.com/groceries/en-GB/products/275280804), about £1.12
- [ ] **Easy peelers** (two per pair, for the fruit piano): 2 × [600 g bag](https://www.tesco.com/shop/en-GB/products/316925730), about £3

**In all: about £101 bought once, plus about £4 of fruit each time.**

Prices inc VAT, checked on the dates on each line below. Back to the [course summary](README.md) · What each week uses in class: [KIT.md](KIT.md)

**How this fits with KIT.md:** KIT.md says what goes on the tables each week. This page is what anyone running the course needs to **buy**, with quantities and costs. Keep the two matching.

## Assumptions
- **Agreed with the Club Manager:** we buy this kit before the course. The breadboard kit is [Python Hackers](../2%20-%20Microbits%20-%20Python%20Hackers/BOM.md)' own shopping list.
- **Reusable with the club's Raspberry Pi Picos:** everything here works with a Pico too.
- **Not counted: the club's 10 Pico kits.** They stay whole, in case we run a Pico course (see [CUPBOARD.md](../../CUPBOARD.md)). Nothing on this list is left off because of them.
- A class of **12** (the most safeguarding allows). The strips, JST leads and fruit are for **pairs**: 6 pairs + 1 spare set = **7 sets**.
- **Not on this list: the micro:bits.** One per student plus 2 spares (an assistant's demo, and cover for one broken or taken home by accident): 14, all V2, each with a USB cable (a data cable, not charge-only), battery pack and batteries. We had 11 (counted 12 December 2026) and bought 3 more Go packs in December 2026 (see [CUPBOARD.md](../../CUPBOARD.md)).
- Prices are **inc VAT**, as ordered (the date is on each line).

## Weeks 2 and 5: light strips, fruit piano and door sensors (7 sets: one per pair, plus a spare)
Each pair shares one light strip and one set of fruit in Week 2 (a pair week), plugged into one of their two micro:bits, and neighbours share a strip in Week 5. So it's one set per two students, not per micro:bit: 12 students make 6 pairs, plus 1 spare set, so **7 sets**.

| Item | Per pair | For 7 sets | Price | Notes |
|---|---|---|---|---|
| [**M5Stack SK6812 light strip**, 50 cm, 30 LEDs, weatherproof](https://thepihut.com/products/m5stack-digital-rgb-led-weatherproof-strip-sk6812) (M5Stack A093) | 1 whole strip | 7 strips = **£39.90** | £5.70 each (The Pi Hut, 13 December 2026) | **Used in:** [Week 2](week_2.md) (the [light strip guide](christmas_lights.md)) and [Week 5: the light strip in Python](tutorials/w5_light_strip.md). Works like a WS2812 (NeoPixel) strip: MakeCode's **neopixel** blocks drive it. It has a **3-pin plug** fitted at its **input** end: a JST lead (below) plugs onto it. No soldering. (Its box also has a converter to a Grove plug: not used.) Runs from the micro:bit's 3V at brightness 40, with no resistor. **Clip on firmly:** with a loose clip it shows only red. Kept whole for now: whether to cut it into 10-light pieces is decided when the strip clips arrive (see [Waiting on a decision](#waiting-on-a-decision-the-strip-clips)). |
| [**3-pin JST leads**, male and female, 10 pairs](https://www.amazon.co.uk/dp/B01DC0KIT2) | 1 male lead | 7 + spares = **1 pack** = **£11.99** | £11.99 (Amazon, December 2026) | **Used in:** [Week 2](week_2.md) and [Week 5](tutorials/w5_light_strip.md): the strip's plug, for the crocodile clips. The male end plugs onto the strip's input plug; its three wires (on ours: green data, red power, white GND) are what the crocodile clips grip. Their ends come covered: strip the last 1 cm of each before the course (with Kuro's wire stripper: see the [kit list](KIT.md#assistant-prep)). Tested 18 December 2026: every colour, clipped on firmly. The female ends are spares. |
| [Kitronik 2485 crocodile leads](https://kitronik.co.uk/products/2485-crocodile-leads-10pk-alligator-clips-with-150mm-leads), 150 mm, pack of 10 in 5 colours | 8 | 56 leads + spares = 6 packs of 10 = **£21.60** (60 leads: 4 spare) | £3.60 a pack (Kitronik, 13 December 2026; the discount starts at 10 packs) | **Used in:** [Week 2: the fruit piano](tutorials/w2_fruit_piano.md), the light strip and [the door alarm](tutorials/w2_door_alarm.md), and [Week 5: the light strip in Python](tutorials/w5_light_strip.md). 3 for the strip's wires, 3 for the fruit piano, 2 for the second door sensor. 150 mm, because the 100 mm ones ([2484](https://kitronik.co.uk/products/2484-crocodile-leads-10pk-alligator-clips-with-100mm-leads)) are too short to reach the strip comfortably. Check the cupboard first. |
| [**Door sensor**: Hailege MC-38 magnetic door switch, normally open, 5 pairs](https://www.amazon.co.uk/dp/B07Z63MFYC) | 2 (one each) | 14 + spares = **4 packs** (20) = **£23.96** | £5.99 a pack of 5 (Amazon, 21 December 2026) | **Used in:** [Week 2: a door alarm](tutorials/w2_door_alarm.md), and Week 5's [challenges](tutorials/w5_challenges.md). A reed switch sealed in a plastic block (about 27 × 14 × 8 mm) with two wires, and its magnet in a second block: no glass, no loose magnets. 20 is 14 for the class, Kuro's own and 5 spare. Python Hackers reuses them. |
| [**Bananas**, loose](https://www.tesco.com/groceries/en-GB/products/275280804) | 1 | 7 bananas = **~£1.12** | ~16p each (Tesco, 12 December 2026) | **Used in:** [Week 2: the fruit piano](tutorials/w2_fruit_piano.md). Week 2's fruit piano, on pin 1. One per pair, plus a spare set. Any supermarket's will do. |
| [**Easy peelers**](https://www.tesco.com/shop/en-GB/products/316925730) (clementines or satsumas), 600 g bag | 2 | 14 = 2 bags = **~£3** | ~£1.50 a bag (Tesco, 12 December 2026) | **Used in:** [Week 2: the fruit piano](tutorials/w2_fruit_piano.md). One the student holds, clipped to GND, and one on pin 2. A 600 g bag is usually 7 or 8 small ones: count them. Any orange will do. |

**Fruit:** buy it the day before Week 2, so it's fresh and firm. Students mustn't eat it afterwards: it's had crocodile clips on it, and been handled by the whole class. Take it home, or compost it.

## Waiting on a decision: the strip clips
Bought (ordered 17 December 2026: see [PURCHASES.md](PURCHASES.md)), but not used in any week yet, so not in the totals above. If we decide to cut the strips into 10-light pieces when they arrive (see [PLAN](../../PLAN.md)), they come into Weeks 2 and 5 and go back in the table and totals; if not, they go to Ruled out.

| Item | Per pair | For 7 sets | Price | Notes |
|---|---|---|---|---|
| [**Strip clips**: DFRobot FIT0865 3-pin LED strip connector cables, single head, pack of 5](https://www.dfrobot.com/product-2470.html) | | 14 clips + spare = **3 packs** = **£6.03**, plus **£14.88** postage | £2.01 a pack when buying 6 (DFRobot, 17 December 2026) | **Used in:** only if the strips are cut into pieces (see [the light strip guide](christmas_lights.md)): not yet. If we cut each strip into **three 10-light pieces**: the first keeps the strip's plug, and the other two each need a clip (10 mm wide, 3 pins, wires already on). 7 strips make 21 pieces, one per student plus spares. Test one cut piece before cutting the rest: the strip's silicone coating may need peeling back from the cut end. Search for the part number, **FIT0865**: the name matches lots of other wires. |

## When it arrived
All unpacked and counted on 17 December 2026: everything was there (see [CUPBOARD.md](../../CUPBOARD.md)). One strip was tried the same day, and lights up on the micro:bit's 3V. It showed only red at first: clipped on again, it showed every colour. On 18 December 2026 the JST leads were tried in place of the converter and jumper wires: they plug straight onto the strip, and the clips grip their stripped wires. The door sensors were tried on 22 December 2026. What's still to try before the course (Week 5 on a real micro:bit): [device_tests.md](device_tests.md).

## Ruled out
- **Jumper wires in the strip's converter** (Amazon's mixed pack, £9.99, bought 17 December 2026): they worked, but the JST leads (18 December 2026) plug straight onto the strip, with one part instead of two. The pack stays in the cupboard, for Python Hackers' breadboards.
