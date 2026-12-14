# Shopping list (BOM): micro:bits: Python Hackers
> **DRAFT.** Order once the test kit has been tried (see [PLAN.md](../../PLAN.md)).

Back to the [course plan](README.md) · What each week uses in class: [KIT.md](KIT.md)

**Agreed with the Club Manager:** we buy this kit before the course. Prices are **inc VAT**, from Kitronik where we've picked a product, otherwise a rough guess marked **~**: check them all before ordering, and postage.

## At a glance: what it costs
A class of **12** (the most safeguarding allows), with a spare kit.

| | In pairs: **7 kits** | One each: **14 kits** |
|---|---|---|
| [1. The board and wires](#1-the-board-and-wires) | £127 | £220 |
| [2. Lights and resistors](#2-lights-and-resistors) | £38 | £49 |
| [3. Buttons and a knob](#3-buttons-and-a-knob) | £10 | £18 |
| [4. The screen](#4-the-screen) | £37 | £65 |
| [5. Sensors](#5-sensors) | £61 | £121 |
| [6. The card reader](#6-the-card-reader) | £63 | £126 |
| [7. Infrared](#7-infrared) | £51 | £90 |
| **The kits** | **about £387** | **about £689** |
| [8. The lock-picking demo](#8-the-lock-picking-demo) (one for the teacher) | £29 | £29 |
| **Total** | **about £416** | **about £718** |

**We plan for pairs.** Kuro already has a see-through lock and picks, so the club buys the kits: **about £390**. Ask for a little more (say £420), as some prices are guesses. Another club starting from nothing needs the demo too: about £416 in all.

## What's in one kit
One box per pair, all push-in (**no soldering, ever**: Kuro can't solder, and students never use hot soldering irons; anything with header pins comes with them fitted, or uses hammer headers).

- A **Kitronik 5609** breakout and breadboard (the micro:bit lies flat), with its 20 jumper wires
- A bag of short breadboard wires
- LEDs: 2 red, 2 yellow, 2 green, 1 RGB
- 6 × 220 Ω resistors
- 4 tall push buttons (the crossing, then the game controller)
- 1 knob (potentiometer)
- 1 OLED screen
- Sensors: ultrasonic distance, PIR motion, a reed switch and a magnet
- 1 card reader, with its card and fob, and 3 more cards
- 1 infrared receiver, 1 infrared LED and a small infrared remote

Plus, from the cupboard: a micro:bit V2, battery pack and USB cable (see [Already in the cupboard](#already-in-the-cupboard)).

## The shopping list
### 1. The board and wires
| Item | Per kit | 7 kits (pairs) | 14 kits (each) | Price | Notes |
|---|---|---|---|---|---|
| [**Kitronik 5609 prototyping system**](https://kitronik.co.uk/products/5609-prototyping-system-for-the-bbc-microbit) | 1 | 7 = **£107.10** | 14 = **£193.20** | £15.30 each, £13.80 for 10+ | An edge-connector breakout and a half-size breadboard on one base, so the micro:bit lies flat. Nothing to solder, and no separate breadboards needed. **Comes with 10 male-to-male and 10 male-to-female jumper wires.** Pins 19 and 20 have no header: see [the screen](#4-the-screen). |
| Spare jumper wires, Kitronik 20 cm: [male-to-male](https://kitronik.co.uk/products/jumper-wires-premium-mm) and [male-to-female](https://kitronik.co.uk/products/jumper-wires-premium-mf) | - | 2 packs of 40 of each = **£12** | the same = **£12** | £3 a pack of 40 | Spares on top of the 5609's 20. The card reader alone takes 6, plus the screen's 4 and the power lines. |
| **Breadboard wire kit:** [840 pieces, 14 lengths (ZHENGYYUU, Amazon)](https://www.amazon.co.uk/Breadboard-Electronic-Bridges-Different-Assorted/dp/B09YXPM1TL/), the same box Kuro has | about 120 (a small bag) | 1 box = **£7.49** | 2 boxes = **£14.98** | £7.49 a box (9 December 2026) | Short solid wires, pre-cut and bent to lie flat, for joins **on** the breadboard (like a button to the − line). Copper-clad aluminium, so they snap if bent back and forth. If it's gone: [The Pi Hut's 140-piece kit](https://thepihut.com/products/jumper-wire-kit-140-piece) (£4) or [Kitronik 2402](https://kitronik.co.uk/collections/wires-leads-connectors/products/2402-small-wire-kit-140-pieces) (£6.60), one per kit. |
| **Subtotal** | | **about £127** | **about £220** | | |

### 2. Lights and resistors
| Item | Per kit | 7 kits (pairs) | 14 kits (each) | Price | Notes |
|---|---|---|---|---|---|
| 5 mm diffused LEDs, Kitronik [red 3504](https://kitronik.co.uk/products/3504-red-5mm-diffused-led-275mcd), [yellow 3506](https://kitronik.co.uk/products/3506-yellow-5mm-diffused-led-125mcd), [green 3505](https://kitronik.co.uk/products/3505-green-5mm-diffused-led-35mcd) | 2 of each | 50 of each = **£10.50** | 100 of each = **£18** | 7p each for 10+, 6p for 100+ | They go missing and get bent: buy plenty. **The green is much dimmer** (35 mCd, against 275 red and 125 yellow): try one before ordering lots. |
| [Kitronik 35125 RGB LED](https://kitronik.co.uk/products/35125-rgb-5mm-diffused-led-60deg-1000mcd-cmn-cathode), 5 mm, diffused, **common cathode** | 1 | 10 = **~£5** | 16 = **~£8** | **~**50p each (not checked) | Week 1's colour mixing. Must be **common cathode** (the longest leg is −) and **diffused**, so the colours blend. Uses three 220 Ω resistors. |
| [**Kitronik 2302 resistor kit**](https://kitronik.co.uk/products/2302-resistor-kit) | 6 × 220 Ω | 1 kit = **£22.80** | 1 kit = **£22.80** | £22.80 | 31 values from 10 Ω to 1 MΩ, 50 of each. Far more than we need, but it lasts for later courses. 100–330 Ω all work for LEDs at 3 V. |
| **Subtotal** | | **about £38** | **about £49** | | |

### 3. Buttons and a knob
| Item | Per kit | 7 kits (pairs) | 14 kits (each) | Price | Notes |
|---|---|---|---|---|---|
| [Kitronik 3414 tactile switches](https://kitronik.co.uk/products/3414-6mm-pcb-mount-tactile-switch-95mm-height), 6 mm, 9.5 mm tall, pack of 25 | 4 | 2 packs = **£5.40** | 3 packs = **£8.10** | £2.70 a pack | Week 1's crossing, then Week 2's four-button game controller. Tall, so easy to press. 4 legs, across the breadboard's middle gap (check one: the legs may need straightening). |
| [Potentiometers (knobs), 10K linear, breadboard friendly](https://thepihut.com/products/panel-mount-10k-potentiometer-breadboard-friendly) | 1 | 7 = **~£5** | 14 = **~£10** | **~**70p each (The Pi Hut: check) | Week 1's colour knob. Pushes straight into a breadboard (Kitronik's are for panels or soldering). |
| **Subtotal** | | **about £10** | **about £18** | | |

### 4. The screen
| Item | Per kit | 7 kits (pairs) | 14 kits (each) | Price | Notes |
|---|---|---|---|---|---|
| [**0.96" OLED display, 128×64, I2C**](https://thepihut.com/products/0-96-oled-display-module-128x64) (SSD1306) | 1 | 7 = **£28** | 14 = **£56** | £4 each (The Pi Hut: not confirmed, its site blocked our search) | Weeks 2 to 6. Pins come fitted, so it pushes into the breadboard. 4 pins: VCC (to 3V), GND (0V), SCL (pin 19), SDA (pin 20). **The pin order varies between makers: read the labels on the ones that arrive.** Swapping VCC and GND can break it. |
| **Hammer headers, for pins 19 and 20:** [starter pack (headers and the jig)](https://thepihut.com/products/gpio-hammer-header-solderless?variant=28950933073), plus [extra male headers](https://thepihut.com/products/gpio-hammer-header-solderless?variant=28950973009) | 2 pins | 1 of each = **~£9** | 1 of each = **~£9** | **~**£6–7 a starter pack, **~**£2 extra males (The Pi Hut: check; the starter pack showed sold out, £6 at Coretec Robotics) | The 5609 has no header on pins 19 and 20 (the screen's I2C pins), just holes. Hammer headers are tapped in with a hammer and the jig: no soldering. Tried on Kuro's 5609, and they work. **An assistant job, before the course.** The extra males are spares for mishaps. |
| **Subtotal** | | **about £37** | **about £65** | | |

**Screen software:** in MakeCode, the **SSD1306_OLED** extension (https://makecode.microbit.org/pkg/tinkertanker/pxt-oled-ssd1306); Kitronik's own OLED extension should also work. MakeCode's Python view shows extension blocks as Python too (not tested yet). For real MicroPython on https://python.microbit.org/, add Kitronik's `ssd1306.py` files to the project (https://github.com/KitronikLtd/micropython-microbit-kitronik-oled). Wiring diagram: [diagrams/oled.png](diagrams/oled.png).

### 5. Sensors
Week 4's alarmed door, and Week 6's vaults. (The distance sensor is Week 2's: how far away, and a parking sensor. It comes back in Week 4's tripwire challenge and Week 6's vaults.) **Every one must run on 3 V and come with its pins fitted:** check the exact part before ordering lots.

| Item | Per kit | 7 kits (pairs) | 14 kits (each) | Price | Notes |
|---|---|---|---|---|---|
| **Ultrasonic distance sensor, 3 V:** [Adafruit RCWL-1601 (4007)](https://thepihut.com/collections/adafruit-sensors/products/ultrasonic-distance-sensor-3v-or-5v-hc-sr04-compatible), The Pi Hut | 1 | 7 = **~£25.50** | 14 = **~£51** | **~**£3.64 each (8 left on 9 December 2026) | How far away things are (Week 2). MakeCode's **sonar** extension reads it. More below. |
| [**Mini PIR motion sensor**](https://thepihut.com/products/breadboard-friendly-mini-pir-motion-sensor-with-3-pin-header), The Pi Hut | 1 | 7 = **~£24.50** | 14 = **~£49** | **~**£3.50 each (£3 to £3.50 seen) | Sees people moving. Breadboard friendly, with a 3-pin header; runs on 3 to 12 V. No extension: a plain digital read. (Not the common HC-SR501: it wants 5 V.) |
| **Reed switch and a magnet** | 1 of each | 7 + 7 = **~£10.50** | 14 + 14 = **~£21** | **~**£1 a switch, **~**50p a magnet (to find) | A door sensor: a magnet closes it. Plain legs that push in. **The glass is thin:** buy a few spares. A small, strong magnet (neodymium) works from further away; keep magnets away from bank cards and phones. |
| **Subtotal** | | **about £61** | **about £121** | | |

**About the distance sensor:**
- **It must run on 3 V:** the ordinary HC-SR04 needs 5 V. The RCWL-1601 is made for 3 V, so it should work on batteries too.
- **Check:** its pins come fitted (no soldering), and its size and pin order, which differ from the HC-SR04 (fix the diagram if needed).
- **Backups:** the same sensor from [DigiKey UK](https://www.digikey.co.uk/en/products/detail/adafruit-industries-llc/4007/9857020) (£3.64, 373 in stock on 9 December 2026; may add delivery), or CPC's [Multicomp Pro PSG04176](https://cpc.farnell.com/multicomp-pro/psg04176/ultrasonic-distance-sensor/dp/SN36937) (£4.21, "works down to 3V", out of stock on 9 December 2026).
- **Not Kitronik's:** the 46114 is discontinued and doesn't work with a micro:bit on batteries; the [46130](https://kitronik.co.uk/products/46130-ultrasonic-distance-sensor-hc-sr04-5v-version)'s title says "3-5V", but its specs say 5 V and it needs a separate 5 V supply.

### 6. The card reader
| Item | Per kit | 7 kits (pairs) | 14 kits (each) | Price | Notes |
|---|---|---|---|---|---|
| [**Joy-it SBC-RFID-RC522** card reader](https://www.rapidonline.com/joy-it-rfid-module-00-0843) (13.56 MHz), Rapid | 1 | 7 = **~£53.20** | 14 = **~£106.40** | **~**£7.60 (£6.33 + VAT) | Week 4's card-reader door, and Week 6's vaults. Joy-it make the **MFRC522** extension for it (approved in MakeCode). Usually comes with a card and a key fob: check, and check its **pins come fitted**. Runs on 3.3 V. |
| Spare 13.56 MHz cards (MIFARE Classic 1K) | 3 | about 25 = **~£10** | about 45 = **~£20** | **~**40p each (to find) | More badges for the door lock (and treasure chests, in Week 4's More to try). |
| **Subtotal** | | **about £63** | **about £126** | | |

**About the card reader:**
- **Its pins are fixed:** the extension always uses pins 13 (SCK), 14 (MISO), 15 (MOSI) and 16 (SDA), plus 3V and 0V. (Joy-it's own instructions swap the MISO and MOSI labels; the extension's code uses 15 for MOSI. Test it.)
- **Other card readers** (the cheap unbranded RC522s) are the same chip, but often come with loose pins to solder: avoid.

### 7. Infrared
Week 3's remote control hacking, and an option for Week 6's vaults.

| Item | Per kit | 7 kits (pairs) | 14 kits (each) | Price | Notes |
|---|---|---|---|---|---|
| [**Infrared receiver, Vishay TSOP38238**](https://thepihut.com/products/ir-infrared-receiver-tsop38238), The Pi Hut | 1 | 10 (with spares) = **~£12** | 16 = **~£19** | **~**£1.20 (£1 + VAT) | Hears a remote control's 38 kHz flashes. Three plain legs that push straight in (no board, nothing to solder); runs on 3 V. Leg order, looking at the dome: OUT, GND, VCC. Read by the **makerbit-ir-receiver** extension (approved in MakeCode, NEC remotes). |
| [**Super-bright 5 mm infrared LED, 940 nm** (25 pack)](https://thepihut.com/products/super-bright-5mm-ir-led-25-pack), The Pi Hut | 1 | 1 pack = **£7.90** | 1 pack = **£7.90** | £7.90 a pack | The micro:bit's own remote: sent by the **makerbit-ir-transmitter** extension, on pin 0, 1 or 2. Wired like Week 1's LED, with a 220 Ω resistor. Spares for the bent ones. |
| **A small infrared remote** that speaks **NEC**: [Adafruit's Mini Remote Control (389)](https://uk.pi-supply.com/products/adafruit-mini-remote-control), or a cheap "car MP3" remote | 1 | 7 = **~£31.50** | 14 = **~£63** | **~**£4.50 (Adafruit, to check; cheap ones about £1.50) | Something to hack. It must use the **NEC** code (most cheap ones do; many TV remotes don't). Each needs a coin battery: check they come with one. |
| **Subtotal** | | **about £51** | **about £90** | | |

**About infrared:**
- **Test one first:** that the receiver extension reads the remote in Python, and that the sender extension and the receiver extension work in one project (both are called `makerbit`).
- **Range:** a pin drives the infrared LED gently (220 Ω), so it may only reach a metre or so. That's fine on a table: test it.

### 8. The lock-picking demo
One set for the teacher, not one per kit: Week 4's demo of how a real lock is picked. **Kuro has his own**, so the club doesn't buy this; it's here for other clubs starting from nothing.

| Item | How many | Price | Notes |
|---|---|---|---|
| [**Large clear practice padlock**](https://thepihut.com/collections/maker-gifts/products/large-clear-practice-padlock), The Pi Hut | 1 | **~£9** (£7.30 + VAT, on sale, December 2026) | A see-through padlock, so the class can see the pins move. Big is easier to see from the back. |
| **A beginner's lock pick set** with tension wrenches and its own clear padlock (many brands, Amazon and others) | 1 | **~£20** (£15 to £21 seen) | The picks, plus a second clear lock for students to look at (or try, if the teacher's happy). |
| **Subtotal** | | **about £29** | |

**Keeping them safe:** the picks stay with the teacher, in the club's kit, not in the students' kit boxes. Owning lock picks is legal in the UK, but carrying them about in public without a good reason can get you into trouble: they live at the club. Students only ever touch the see-through practice locks, and only if the teacher says so.

## Already in the cupboard
Not on this list (see [CUPBOARD.md](../../CUPBOARD.md)):
- **micro:bits** (all V2), battery packs, USB cables, storage boxes.
- **From Blocks to Python:** the light strip pieces (8 lights, each with a Grove to male jumper cable) and crocodile leads (see [its BOM](../1%20-%20Microbits%20-%20Blocks%20to%20Python/BOM.md)). The strip can be a flashing alarm light in Week 6.
- **Kuro's own Kitronik 5609:** the **assistant demo board**, and for trying the builds before ordering the rest.
- **Not counted: the club's 10 Pico kits.** They have breadboards, wires, resistors and LEDs, but they stay whole in case we run a Pico course. Nothing here is left off because of them. (Apart from the micro:bit breakouts, everything on this list works with a Pico too: 3.3 V, the same resistors.)
- **Paper and pens** for the test tables, the safe-cracking tally and Week 6's vulnerability reports.

## Ruled out, and why
- **Servos:** a servo can draw enough power to make the micro:bit restart, and giving it its own batteries is a lot of wiring for a lifting sign. They're left for [micro:bits: Python Robotics](../3%20-%20Microbits%20-%20Python%20Robotics/README.md).
- **A joystick:** the four-button controller is built from parts we already have, and teaches more.
- **A keypad:** a bare membrane keypad needs 7 pins and has no MakeCode extension. Codes are typed on buttons instead.
- **Humidity and soil sensors:** fun, but they don't fit the course's security theme, and the alarm's three senses are plenty for one week.
- **A camera at the door:** real security systems photograph people as they swipe in, but we never take or keep photos of students.
- **4tronix Bit:170** (about £6.30, a cheaper breakout): its headers need soldering, and the micro:bit stands up rather than lying flat.
- **Kitronik's :VIEW Graphics128** ([a plug-in screen](https://kitronik.co.uk/products/56115-kitronik-view-graphics128-oled-display-128x64-for-bbc-micro-bit), £13.80 each for 10+, about £195 for 14): no wiring, so not a breadboard project, and much dearer.

## Check before ordering
- [ ] Cupboard count (micro:bits, battery packs, cables, crocodile clips, any leftover LEDs, resistors, buttons and jumper wires).
- [ ] **A test kit first:** one of each exact part on this list (not a near match from a starter pack), built into every week's circuit on Kuro's 5609 (see [PLAN.md](../../PLAN.md)). Especially the screen; the button across the gap; the knob's leg spacing; the RGB LED's leg order; the distance sensor, on USB and on batteries; each new sensor at 3 V; and the card reader with its extension.
- [ ] Find the parts still marked "to find": the reed switches and magnets, and spare cards.
- [ ] Prices still right, and postage included.
- [ ] Then update KIT.md to match this list.
