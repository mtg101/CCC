# Shopping list (BOM): Intro to micro:bit
> **DRAFT.** Don't order yet. Finalise this once the 6-week plan is agreed (see [PLAN.md](../../PLAN.md)). The plan decides whether it's one kit per student or per pair.

Back to the [course plan](README.md) · What each week uses in class: [KIT.md](KIT.md)

**How this fits with KIT.md:** KIT.md says what goes on the tables each week. This page is only what we still need to **buy**, with quantities and costs. When the plan is agreed, update both so they match.

## Assumptions
- **Two lists:** what the Blocks course needs (light strips and crocodile clips, for Week 6), and the breadboard kit for the planned [micro:bit Inventors](../../Other%20Courses/IDEAS.md#microbit-inventors-a-whole-course-on-the-breadboard) course, **only bought if we decide to run it**.
- **Reusable with the club's Raspberry Pi Picos:** apart from the micro:bit breakouts, everything here works with a Pico too. Like the micro:bit, the Pico runs at 3.3 V, so the same resistors are right.
- A class of **12**, plus **2 spare kits** (things break, go missing, or a 13th student turns up). So **14 kits** if it's one each, or **7** (6 pairs + 1 spare) if it's pairs.
- **Already in the cupboard, not on this list:** micro:bits, battery packs, USB cables, and storage boxes like the ones the micro:bits are kept in (for the kits too, with small pots or bags for the loose parts). The micro:bits are all V2 (checked). (Still to do: count them, and test the cables are data cables. See KIT.md.)
- Budget matters. Prices are **inc VAT**, from Kitronik where we've picked a product (so it can all be one order), otherwise a rough guess marked **~**. Check before ordering.

## For the Blocks course: Week 6's light strips
| Item | Per kit | 14 kits (each) | 7 kits (pairs) | Price | Notes |
|---|---|---|---|---|---|
| [**WS2812 strip**, 1 m, 30 LEDs](https://thepihut.com/products/flexible-rgb-led-strip-neopixel-ws2812-sk6812-compatible-30-led-metre?variant=40999911096515) | ⅓ or ½ a strip | 5 strips = **£37.50** (cut in 3) | 3 strips = **£22.50** (cut in 3) | £7.50 each (The Pi Hut) | Cut each strip into 2–3 pieces (10–15 LEDs). Cut on the marked copper pads. For Week 6's light strips. |
| [**3-pin LED strip-to-wire clips, 10 mm**](https://thepihut.com/products/3-pin-led-strip-connectors-strip-to-wire-10mm?variant=41767691223235), pack of 5 | 1 | 15 = 3 packs = **£9** | 9 = 2 packs = **£6** | £3 a pack (The Pi Hut) | Gives each cut piece wires without soldering. Check the crocodile clips grip the wire ends. |
| [Kitronik 2484 crocodile leads](https://kitronik.co.uk/products/2484-crocodile-leads-10pk-alligator-clips-with-100mm-leads), 100 mm, pack of 10 in 5 colours | 4 | 6 packs = **£19.44** | 3 packs = **£9.72** | £3.24 a pack (£3.00 for 10+) | Short, so they don't tangle on the table. If 100 mm is too short to reach the strip, the [150 mm pack (2485)](https://kitronik.co.uk/products/2485-crocodile-leads-10pk-alligator-clips-with-150mm-leads) is £3.60. 3 for a strip piece (data, GND, power), plus one spare. Generally useful kit for later courses too. Check the cupboard first. |

**Rough total:** about **£66** for 14 kits (each) or **£38** for 7 kits (pairs), plus about £5 postage for The Pi Hut.

## For micro:bit Inventors, only if we run it: the breadboard kit
The planned [micro:bit Inventors](../../Other%20Courses/IDEAS.md#microbit-inventors-a-whole-course-on-the-breadboard) course uses this for all six weeks: its own buttons, traffic lights, dimmers, sensors, a screen. Don't buy it for the Blocks course. The light strips and crocodile leads above get reused.

**No soldering, ever:** Russell can't solder, and students never use hot soldering irons. Every part must push in, clip on or plug in. If a part needs header pins, they must come already fitted, or be hammer headers.

| Item | Per kit | 14 kits (each) | 7 kits (pairs) | Price | Notes |
|---|---|---|---|---|---|
| [**Kitronik 5609 prototyping system**](https://kitronik.co.uk/products/5609-prototyping-system-for-the-bbc-microbit) | 1 | 14 = **£193.20** | 7 = **£107.10** | £15.30 each, £13.80 each for 10+, £12.60 for 50+ (Kitronik, inc VAT) | The preferred breadboard: an edge-connector breakout and a half-size breadboard on one base, so the micro:bit lies flat. Nothing to solder. Replaces separate breadboards. **Comes with 10 male-to-male and 10 male-to-female jumper wires.** Pins 19 and 20 have no header (the screens need them: see below). |
| Spare jumper wires, Kitronik 20 cm: [male-to-male](https://kitronik.co.uk/products/jumper-wires-premium-mm) and [male-to-female](https://kitronik.co.uk/products/jumper-wires-premium-mf) | - | 2 packs of 40 of each = **£12** | 2 packs of 40 of each = **£12** | £3 a pack of 40 | Spares: each 5609 already comes with 10 of each, and the traffic lights use 4. They're cheap and always useful, so 160 extra. 20 cm is Kitronik's only length. |
| 5 mm diffused LEDs, Kitronik [red 3504](https://kitronik.co.uk/products/3504-red-5mm-diffused-led-275mcd), [yellow 3506](https://kitronik.co.uk/products/3506-yellow-5mm-diffused-led-125mcd), [green 3505](https://kitronik.co.uk/products/3505-green-5mm-diffused-led-35mcd) | 2 of each | 100 of each = **£18** | 50 of each = **£10.50** | Sold singly: 7p each for 10+, 6p for 100+ | They go missing and get bent: buy plenty. No built-in resistor. **The green is much dimmer** (35 mCd, against 275 red and 125 yellow): try one before ordering 100. |
| [**Kitronik 2302 resistor kit**](https://kitronik.co.uk/products/2302-resistor-kit): 220 Ω for the LEDs | 6 × 220 Ω | 1 kit = **£22.80** | 1 kit = **£22.80** | £22.80 | 31 values from 10 Ω to 1 MΩ (the E6 series: 10, 15, 22, 33, 47, 68 in each tenfold range), 50 of each. Far more than we need, but it covers every value and lasts for later courses. 100–330 Ω all work for LEDs at 3 V. |
| [Kitronik 3414 tactile switches](https://kitronik.co.uk/products/3414-6mm-pcb-mount-tactile-switch-95mm-height), 6 mm, 9.5 mm tall, pack of 25 | 2 | 2 packs = **£5.40** | 1 pack = **£2.70** | £2.70 a pack | Tall, so easy to press. 4 legs: they sit across the breadboard's middle gap (the page doesn't say so: check one, the legs may need straightening). |
| [**0.96" OLED display, 128×64, I2C**](https://thepihut.com/products/0-96-oled-display-module-128x64) (SSD1306) | 1 | 14 = **£56** | 7 = **£28** | £4 each (The Pi Hut: check, the site blocked our search, so the price and stock aren't confirmed) | Pins come soldered on, so it pushes straight into the breadboard. 4 pins: VCC (to the breakout's 3V), GND (0V), SCL (pin 19), SDA (pin 20). **The pin order varies between makers: read the labels on the ones that arrive.** Swapping VCC and GND can break the screen. |
| **Pins 19 and 20 without soldering:** GPIO hammer headers, [starter pack (headers and the installation jig)](https://thepihut.com/products/gpio-hammer-header-solderless?variant=28950933073), plus [extra male headers](https://thepihut.com/products/gpio-hammer-header-solderless?variant=28950973009) if needed | 2 pins | 1 starter pack, plus extra males if a header doesn't stretch to every board | 1 starter pack | **~** (The Pi Hut: check) | The 5609's breakout has no header on pins 19 and 20 (the I2C pins the screen needs), just pad holes. **No soldering, by anyone**, so hammer headers: solderless, tapped in with a hammer, using the jig. Sold as a 2×20 block for a Raspberry Pi, so **check first** that a piece fits those two holes on Russell's 5609, and how many boards one header does. Fitting them is a helper job. If they don't fit: a breakout with every pin already fitted (like Kitronik's edge connector breakout, 5601B), or a screen that plugs straight into the micro:bit (below). |
| Jumper wires | 4 | (in the kits) | (in the kits) | - | Male-to-female, from the breakout's 3V, 0V, 19 and 20 to the screen's line of holes. Each 5609 comes with 10. |
| [Potentiometers (turning knobs), 10K linear, breadboard friendly](https://thepihut.com/products/panel-mount-10k-potentiometer-breadboard-friendly) | 1 | 14 = **~£10** | 7 = **~£5** | **~**70p each (The Pi Hut: check) | Week 3's dimmers. Its legs push straight into a breadboard. Kitronik's 10K pots are for panels or soldering, so not theirs. |
| [Light sensors: Kitronik standard LDR](https://kitronik.co.uk/products/standard-ldr) | 1 | 14 = **~£3** | 7 = **~£2** | **~**20p each (Kitronik: check) | Week 4. Optional: the micro:bit has its own light sensor, but one on the breadboard teaches the wiring. With a 10 kΩ resistor from the resistor kit. |
| [Kitronik clippable servo](https://kitronik.co.uk/products/25105-clippable-servo) | - | **~£15–25** for 5 | **~£15–25** for 5 | **~**£3–5 each (Kitronik: check) | Stretch goal only, a few for the room. Made for the micro:bit: it connects with crocodile clips, so no breadboard wiring and no soldering. Cheaper option: a plain [TowerPro SG90](https://thepihut.com/products/towerpro-servo-motor-sg90-analog) (£4, The Pi Hut), wired with jumper wires. **Check first** that one runs from the micro:bit without making it restart. |

**Rough total:** about **£335** for 14 kits (each) or **£205** for 7 kits (pairs), with the screens, before the pins 19 and 20 fix (still to choose).

- With the 5609 we don't need separate breadboards: everything goes on its breadboard.
- The screens' wiring diagram: [diagrams/oled.png](diagrams/oled.png).
- **Software:** in MakeCode, the **SSD1306_OLED** extension (https://makecode.microbit.org/pkg/tinkertanker/pxt-oled-ssd1306); Kitronik's own OLED extension should also work. MakeCode's Python view shows extension blocks as Python too (not tested yet). For real MicroPython on https://python.microbit.org/, add Kitronik's `ssd1306.py` files to the project (https://github.com/KitronikLtd/micropython-microbit-kitronik-oled).
- **The plug-in screen**, which isn't a breadboard project: Kitronik's [:VIEW Graphics128](https://kitronik.co.uk/products/56115-kitronik-view-graphics128-oled-display-128x64-for-bbc-micro-bit), a screen with its own edge connector the micro:bit plugs into instead of the breakout. £13.80 each for 10+ (£15 for fewer), so about £195 for 14.
- **Check before ordering:** buy one screen first, get pins 19 and 20 working on Russell's 5609 without soldering, and run through the checks in [PLAN.md](../../PLAN.md).

## Russell's Kitronik 5609 prototyping system
We already have one. Use it as the **helper demo board**, and to try the Inventors builds before ordering the rest. If budget is tight, the 4tronix Bit:170 (about £6.30, The Pi Hut) is the cheaper option, but its headers need soldering (so it's out: no soldering, ever) and the micro:bit stands up rather than lying flat.

## Check before ordering
- [ ] Cupboard count done (micro:bits, battery packs, cables, crocodile clips, any leftover LEDs, resistors, buttons and jumper wires).
- [ ] Buy **one** strip first: check a 10-LED piece runs from the micro:bit's own power at low brightness (brightness 40 or less, like christmas_lights.md), and that the crocodile clips grip the strip clip's wires.
- [ ] Prices still right, and postage included.
- [ ] Then update KIT.md to match this list.
- [ ] Inventors only, if we run it: one screen and one way of fitting pins 19 and 20 without soldering, tried on Russell's 5609 before ordering the rest.
