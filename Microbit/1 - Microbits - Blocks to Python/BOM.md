# Shopping list (BOM): micro:bits: Blocks to Python

**Short link to this page: [mtg101.github.io/CCC/mb-btp-bom](https://mtg101.github.io/CCC/mb-btp-bom)** ([TV version](https://mtg101.github.io/CCC/mb-btp-bom/tv))

> **All bought and delivered** (from Kitronik and The Pi Hut by 15 December 2026, and Amazon's jumper wires by 17 December 2026). This page is what we bought and why, for the next time we run the course, or another club. The fruit is bought each time. What we bought, and what it cost: [PURCHASES.md](PURCHASES.md).

## At a glance: what it costs
**About £75, bought once, plus about £4 of fruit each time the course runs**, for a class of 12: light strips £43.89 (with postage), jumper wires £9.99 and crocodile leads £21.60. (We also spent £6 on Grove cables that turned out not to fit: see Ruled out, below.)

You also need **a micro:bit for each student, plus 2 spares**: 14, each with a USB cable and battery pack. We had them already. A club with none needs 14 × [micro:bit V2 Go pack](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack) (£18 each at Kitronik, 13 December 2026: £252), so about £327 in all, from nothing.

Prices inc VAT. Kitronik's prices, postage and stock checked 13 December 2026 (all in stock). The Pi Hut's prices and stock checked 13 December 2026 (the strips: 11 left). Amazon's jumper wires checked 17 December 2026.

Back to the [course plan](README.md) · What each week uses in class: [KIT.md](KIT.md)

**How this fits with KIT.md:** KIT.md says what goes on the tables each week. This page is what anyone running the course needs to **buy**, with quantities and costs. Keep the two matching.

## Assumptions
- **Agreed with the Club Manager:** we buy this kit before the course. The breadboard kit is [Python Hackers](../2%20-%20Microbits%20-%20Python%20Hackers/BOM.md)' own shopping list.
- **Reusable with the club's Raspberry Pi Picos:** everything here works with a Pico too.
- **Not counted: the club's 10 Pico kits.** They stay whole, in case we run a Pico course (see [CUPBOARD.md](../../CUPBOARD.md)). Nothing on this list is left off because of them.
- A class of **12** (the most safeguarding allows). The strips, jumper wires and fruit are for **pairs**: 6 pairs + 1 spare set = **7 sets**.
- **Not on this list: the micro:bits.** One per student plus 2 spares (an assistant's demo, and cover for one broken or taken home by accident): 14, all V2, each with a USB cable (a data cable, not charge-only), battery pack and batteries. We had 11 (counted 12 December 2026) and bought 3 more Go packs in December 2026 (see [CUPBOARD.md](../../CUPBOARD.md)).
- Prices are **inc VAT**, as ordered on 13 December 2026.

## Weeks 2 and 5: light strips and fruit piano (7 sets: one per pair, plus a spare)
Each pair shares one light strip piece and one set of fruit in Week 2 (a pair week), plugged into one of their two micro:bits, and neighbours share a strip in Week 5. So it's one set per two students, not per micro:bit: 12 students make 6 pairs, plus 1 spare set, so **7 sets**.

| Item | Per pair | For 7 sets | Price | Notes |
|---|---|---|---|---|
| [**M5Stack SK6812 light strip**, 50 cm, 30 LEDs, weatherproof](https://thepihut.com/products/m5stack-digital-rgb-led-weatherproof-strip-sk6812) (M5Stack A093) | 1 piece of 8 lights, cut from the end with the plug | 7 strips = **£39.90** | £5.70 each (The Pi Hut, 13 December 2026: only 11 left) | Works like a WS2812 (NeoPixel) strip: MakeCode's **neopixel** blocks drive it. It has a **3-pin plug** fitted at its **input** end, and in its box a short **converter** from that plug to a Grove plug (4 holes: yellow data, red power, black GND, white not used). So: plug the converter into the input end, push a male-to-male jumper wire (below) into each of its yellow, red and black holes, and cut the first **8 lights** off that end with scissors (through the silicone coating, at the marked cut points). No soldering. The other **22 lights** of each strip are kept for later courses (see below). |
| [**Jumper wires**, 10 cm, a mixed pack: male/male, male/female and female/female](https://www.amazon.co.uk/dp/B0BRMHXMPX) | 3 male-to-male | 21 + spares = **1 pack** = **£9.99** | £9.99 (Amazon, 17 December 2026, free postage) | One pushed into each of the yellow, red and black holes of the strip's converter plug (they grip firmly: tested 17 December 2026), for the crocodile clips to grip; in [Python Hackers](../2%20-%20Microbits%20-%20Python%20Hackers/KIT.md), their other ends push into the breadboard. The pack's other kinds are spares for the club. |
| [Kitronik 2485 crocodile leads](https://kitronik.co.uk/products/2485-crocodile-leads-10pk-alligator-clips-with-150mm-leads), 150 mm, pack of 10 in 5 colours | 7 | 49 leads + spares = 6 packs of 10 = **£21.60** (60 leads: 11 spare) | £3.60 a pack (Kitronik, 13 December 2026; the discount starts at 10 packs) | 3 for the strip's wires, 3 for the fruit piano, 1 spare. 150 mm, because the 100 mm ones ([2484](https://kitronik.co.uk/products/2484-crocodile-leads-10pk-alligator-clips-with-100mm-leads)) are too short to reach the strip comfortably. Check the cupboard first. |
| [**Bananas**, loose](https://www.tesco.com/groceries/en-GB/products/275280804) | 1 | 7 bananas = **~£1.12** | ~16p each (Tesco, 12 December 2026) | Week 2's fruit piano, on pin 1. One per pair, plus a spare set. Any supermarket's will do. |
| [**Easy peelers**](https://www.tesco.com/shop/en-GB/products/316925730) (clementines or satsumas), 600 g bag | 2 | 14 = 2 bags = **~£3** | ~£1.50 a bag (Tesco, 12 December 2026) | One the student holds, clipped to GND, and one on pin 2. A 600 g bag is usually 7 or 8 small ones: count them. Any orange will do. |

**Why 7 whole strips, cut down:** nobody sells a short strip with wires already on, ready to clip to: guides tell you to solder them, and we don't solder. A piece cut from the middle of a strip needs a strip clip to give it wires, and the only good ones (pre-wired, [DFRobot FIT0865](https://thepihut.com/products/3-pin-led-strip-connector-cables-single-head-5-pieces)) were out of stock in the UK in December 2026; the bare clips you push your own wires into are too fiddly. So each pair gets the plug end of a whole strip, and the leftover 22-light pieces wait in the cupboard. (8 lights is also about the most a micro:bit's 3V pin should power.)

**Ruled out: Grove to male jumper cables** ([Seeed 110990210](https://thepihut.com/collections/new-products-maker/products/grove-4-pin-male-jumper-to-grove-4-pin-conversion-cable-5-pcs-per-pack), 3 packs of 5, £6, bought December 2026). They were meant to plug into the strip, but the strip has a 3-pin plug, and its converter ends in a Grove plug: two plugs don't fit together (found 16 December 2026). Male-to-male jumper wires pushed into the converter's plug do the job instead. The 15 cables are in the cupboard, for anything with a Grove socket.

**Later, not in this order:** DFRobot FIT0865 pre-wired strip clips (pack of 5, about £2.80 at The Pi Hut), when they're back in stock. With them, the 7 leftover 22-light pieces become more strips for later courses (cut them shorter, or use them whole with their own power: see [christmas_lights.md](christmas_lights.md)).

**Fruit:** buy it the day before Week 2, so it's fresh and firm. Students mustn't eat it afterwards: it's had crocodile clips on it, and been handled by the whole class (and ask the Club Manager about allergies first). Take it home, or compost it.

## When it arrives
Delivered by 15 December 2026: these are now on the to-do list in [PLAN.md](../../PLAN.md).
- Test one strip before cutting all 7 (see [PLAN.md](../../PLAN.md)): which end is the **input** (the arrows on the strip point away from it), the converter fits its plug, male-to-male jumpers grip the converter's Grove plug, the wire colours (yellow data, red power, black GND), the crocodile clips grip the jumpers, the cut marks show through the coating, and an 8-light piece runs from the micro:bit's own power at brightness 40 or less.
- Update the micro:bit count in [CUPBOARD.md](../../CUPBOARD.md) (11 + 3 = 14), and add the strips, jumper wires and crocodile leads.
