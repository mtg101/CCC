# Shopping list (BOM): micro:bits: Blocks to Python

**Short link to this page: [mtg101.github.io/CCC/mb-btp-bom](https://mtg101.github.io/CCC/mb-btp-bom)** ([TV version](https://mtg101.github.io/CCC/mb-btp-bom/tv))

> **All bought** (from Kitronik and The Pi Hut, delivered by 15 December 2026; Amazon's JST leads, by 18 December 2026; DFRobot's strip clips, ordered 17 December 2026). This page is what we bought and why, for the next time we run the course, or another club. The fruit is bought each time. What we bought, and what it cost: [PURCHASES.md](PURCHASES.md).

## At a glance: what it costs
**About £98, bought once, plus about £4 of fruit each time the course runs**, for a class of 12: light strips £43.89 (with postage), strip clips £20.91 (with postage), JST leads £11.99 and crocodile leads £21.60. Plus a wire stripper (Kuro's own: £8.99, from nothing) to strip the leads' wires once, before the course.

You also need **a micro:bit for each student, plus 2 spares**: 14, each with a USB cable and battery pack. We had them already. A club with none needs 14 × [micro:bit V2 Go pack](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack) (£18 each at Kitronik, 13 December 2026: £252), so about £359 in all, from nothing (with the wire stripper).

Prices inc VAT. Kitronik's prices, postage and stock checked 13 December 2026 (all in stock). The Pi Hut's prices and stock checked 13 December 2026 (the strips: 11 left). DFRobot's strip clips checked 17 December 2026; Amazon's JST leads bought December 2026; Amazon's wire stripper bought December 2026.

Back to the [course plan](README.md) · What each week uses in class: [KIT.md](KIT.md)

**How this fits with KIT.md:** KIT.md says what goes on the tables each week. This page is what anyone running the course needs to **buy**, with quantities and costs. Keep the two matching.

## Assumptions
- **Agreed with the Club Manager:** we buy this kit before the course. The breadboard kit is [Python Hackers](../2%20-%20Microbits%20-%20Python%20Hackers/BOM.md)' own shopping list.
- **Reusable with the club's Raspberry Pi Picos:** everything here works with a Pico too.
- **Not counted: the club's 10 Pico kits.** They stay whole, in case we run a Pico course (see [CUPBOARD.md](../../CUPBOARD.md)). Nothing on this list is left off because of them.
- A class of **12** (the most safeguarding allows). The strips, JST leads and fruit are for **pairs**: 6 pairs + 1 spare set = **7 sets**.
- **Not on this list: the micro:bits.** One per student plus 2 spares (an assistant's demo, and cover for one broken or taken home by accident): 14, all V2, each with a USB cable (a data cable, not charge-only), battery pack and batteries. We had 11 (counted 12 December 2026) and bought 3 more Go packs in December 2026 (see [CUPBOARD.md](../../CUPBOARD.md)).
- Prices are **inc VAT**, as ordered on 13 December 2026.

## Weeks 2 and 5: light strips and fruit piano (7 sets: one per pair, plus a spare)
Each pair shares one light strip and one set of fruit in Week 2 (a pair week), plugged into one of their two micro:bits, and neighbours share a strip in Week 5. So it's one set per two students, not per micro:bit: 12 students make 6 pairs, plus 1 spare set, so **7 sets**.

| Item | Per pair | For 7 sets | Price | Notes |
|---|---|---|---|---|
| [**M5Stack SK6812 light strip**, 50 cm, 30 LEDs, weatherproof](https://thepihut.com/products/m5stack-digital-rgb-led-weatherproof-strip-sk6812) (M5Stack A093) | 1 whole strip, until it's cut; then one 10-light piece each | 7 strips = **£39.90** | £5.70 each (The Pi Hut, 13 December 2026: only 11 left) | Works like a WS2812 (NeoPixel) strip: MakeCode's **neopixel** blocks drive it. It has a **3-pin plug** fitted at its **input** end: a JST lead (below) plugs onto it. No soldering. (Its box also has a converter to a Grove plug: not used.) Runs from the micro:bit's 3V at brightness 40, with no resistor. **Clip on firmly:** with a loose clip it shows only red. Kept whole for now: whether to cut it into 10-light pieces with the strip clips (below) is decided when they arrive (see [PLAN](../../PLAN.md)). |
| [**Strip clips**: DFRobot FIT0865 3-pin LED strip connector cables, single head, pack of 5](https://www.dfrobot.com/product-2470.html) | | 14 clips + spare = **3 packs** = **£6.03**, plus **£14.88** postage | £2.01 a pack when buying 6 (DFRobot, 17 December 2026) | If we cut each strip into **three 10-light pieces**: the first keeps the strip's plug, and the other two each need a clip (10 mm wide, 3 pins, wires already on). 7 strips make 21 pieces, one per student plus spares. Test one cut piece before cutting the rest: the strip's silicone coating may need peeling back from the cut end. Search for the part number, **FIT0865**: the name matches lots of other wires. |
| [**3-pin JST leads**, male and female, 10 pairs](https://www.amazon.co.uk/dp/B01DC0KIT2) | 1 male lead | 7 + spares = **1 pack** = **£11.99** | £11.99 (Amazon, December 2026) | The male end plugs onto the strip's input plug; its three wires (on ours: green data, red power, white GND) are what the crocodile clips grip. Their ends come covered: strip the last 1 cm of each before the course (the wire stripper, below). Tested 18 December 2026: every colour, clipped on firmly. The female ends are spares. |
| [**Wire stripper**, automatic, 10 to 24 AWG, with a cutter](https://www.amazon.co.uk/dp/B0DYRT82GN) (VCELINK) | | **1** = **£8.99** (Kuro's own: not in the club's total) | £8.99 (Amazon, December 2026) | Kuro strips the JST leads' wires once, before the course (they're 22 AWG). The club can borrow it, or buy one later. **For thinner wire too** (down to 30 AWG, like the thin wires in other kits): [Hakko CSP-30-1, 20 to 30 AWG](https://thepihut.com/products/hakko-professional-quality-20-30-awg-wire-strippers), £18.90 (The Pi Hut, 19 December 2026). A stripper for thick wire only (marked 0.75, in mm²) is far too big. |
| [Kitronik 2485 crocodile leads](https://kitronik.co.uk/products/2485-crocodile-leads-10pk-alligator-clips-with-150mm-leads), 150 mm, pack of 10 in 5 colours | 7 | 49 leads + spares = 6 packs of 10 = **£21.60** (60 leads: 11 spare) | £3.60 a pack (Kitronik, 13 December 2026; the discount starts at 10 packs) | 3 for the strip's wires, 3 for the fruit piano, 1 spare. 150 mm, because the 100 mm ones ([2484](https://kitronik.co.uk/products/2484-crocodile-leads-10pk-alligator-clips-with-100mm-leads)) are too short to reach the strip comfortably. Check the cupboard first. |
| [**Bananas**, loose](https://www.tesco.com/groceries/en-GB/products/275280804) | 1 | 7 bananas = **~£1.12** | ~16p each (Tesco, 12 December 2026) | Week 2's fruit piano, on pin 1. One per pair, plus a spare set. Any supermarket's will do. |
| [**Easy peelers**](https://www.tesco.com/shop/en-GB/products/316925730) (clementines or satsumas), 600 g bag | 2 | 14 = 2 bags = **~£3** | ~£1.50 a bag (Tesco, 12 December 2026) | One the student holds, clipped to GND, and one on pin 2. A 600 g bag is usually 7 or 8 small ones: count them. Any orange will do. |

**Fruit:** buy it the day before Week 2, so it's fresh and firm. Students mustn't eat it afterwards: it's had crocodile clips on it, and been handled by the whole class (and ask the Club Manager about allergies first). Take it home, or compost it.

## When it arrived
All unpacked and counted on 17 December 2026: everything was there (see [CUPBOARD.md](../../CUPBOARD.md)). One strip was tried the same day, and lights up on the micro:bit's 3V. It showed only red at first: clipped on again, it showed every colour. On 18 December 2026 the JST leads were tried in place of the converter and jumper wires: they plug straight onto the strip, and the clips grip their stripped wires. Nothing else needs testing before the course (see [device_tests.md](device_tests.md)).

## Ruled out
- **Jumper wires in the strip's converter** (Amazon's mixed pack, £9.99, bought 17 December 2026): they worked, but the JST leads (18 December 2026) plug straight onto the strip, with one part instead of two. The pack stays in the cupboard, for Python Hackers' breadboards.
