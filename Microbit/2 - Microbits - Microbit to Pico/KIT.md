# Kit list: micro:bits: micro:bit to Pico
Back to the [course plan](README.md). Everything the course uses: what we still have to buy (**Buy**, on the [BOM](BOM.md), bought before the course starts), and what's already ours (**Ours**: in the [cupboard](../../CUPBOARD.md), Kuro's, or the school's).

> **A plan, not a course yet:** Weeks 1 and 2 are drafted, so their kit is listed in full. Weeks 3 to 6 are a [sketch](README.md#the-plan-and-whats-still-open): their kit is what we expect, to be filled in as they're written.

Numbers assume a class of **12 students in pairs** (the most safeguarding allows), so 6 kits on the tables plus a spare. Each kit lives in its own box, with small pots or bags for the loose parts, and **everything goes back in the box at the end of every class**.

## Every week
| Item | How many | Where from | Used in | Notes |
|---|---|---|---|---|
| Laptops with Chrome or Edge | 1 per pair (2 is better) | Ours (borrowed from the school: see [CUPBOARD](../../CUPBOARD.md)) | Every week | One builds, one codes. **Nothing gets installed on them:** every editor is a web page. Chrome and Edge send code straight to the micro:bit (and, to be tried, the Pico) through the USB cable. |
| Projector or big screen | 1 | Ours (the classroom's TV) | Every week (the short link and TV page) | For this week's short link and the wiring diagram. |
| **Kit box** (one per pair, plus a spare) | 7 (the spare is also the assistants' demo kit) | Ours (cupboard's storage boxes) | Weeks 1 to 4, at least | See below. |

## Weeks 1 and 2: the micro:bit
| Item | How many | Where from | Notes |
|---|---|---|---|
| BBC micro:bit **V2** | 1 per student (12) + 2 spare: 14, the club's own | Ours (cupboard; another club: [micro:bit V2 Go pack](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack), £18 with its cable and battery pack, Kitronik, 14 December 2026) | V2 for the speaker and the touch logo. All the club's are V2. Each pair has two: one in the breadboard, and one free for More challenges. |
| Micro-USB **data** cable | 1 per micro:bit + spares | Ours (one with each micro:bit) | Charge-only cables look identical and won't download. Test them before Week 1. |

### In each kit box
All **Buy**, on the [BOM](BOM.md).

| Item | How many | Used in |
|---|---|---|
| Kitronik 5609 prototyping system (breakout and breadboard on one base), with **hammer headers on pins 19 and 20** | 1 | [Week 1](week_1.md) and [Week 2](week_2.md) (pins 19 and 20 in Week 2) |
| Jumper wires, **female-to-male** (10 in the 5609 box, plus spares): from the breakout's pins (male) to the breadboard | 10 or more | [Week 1](week_1.md) and [Week 2](week_2.md) |
| Bag of breadboard wires (pre-cut, lie flat): for short joins on the breadboard | about 100, a share of the big box (7 kits); a second box is the club's spares | [Week 1](week_1.md) and [Week 2](week_2.md) |
| Red, yellow (amber) and green LEDs | 2 of each | [Week 1: Start here](week_1.md), [traffic lights](tutorials/w1_traffic_lights.md), [the crossing](tutorials/w1_crossing.md) |
| 220 Ω resistors (red, red, brown), for the LEDs | 6 | [Week 1](week_1.md)'s lights |
| Tall buttons (tactile switches) | 4 | [Week 1: the crossing](tutorials/w1_crossing.md) (1); [Week 2: the game controller](tutorials/w2_controller.md) (all 4) |
| Knob (10K potentiometer) | 1 | [Week 1: the colour knob](tutorials/w1_knob.md) |
| RGB LED (common cathode, diffused) | 1 | [Week 1: the colour knob](tutorials/w1_knob.md) |
| OLED screen, 128 × 64, I2C | 1 | [Week 2](week_2.md) |

## Weeks 3 to 6: the Pico (expected)
| Item | How many | Where from | Notes |
|---|---|---|---|
| **Raspberry Pi Pico kit:** a Pico with its pins fitted (the original Pico: no WiFi), a half-size breadboard, jumper wires, LEDs, resistors and a micro-USB cable | 1 per pair: 6, and 4 spare | **Ours**: the club's 10 ([CUPBOARD](../../CUPBOARD.md#raspberry-pi-pico-kits-10-counted-12-december-2026); another club: any Pico with its pins fitted, and a breadboard) | Still to check: what's in each kit's bag of small parts, and that all 10 match. MicroPython goes on each Pico before the course. |
| The kit box's knob, buttons, RGB LED and screen | as above | **Buy** (the same ones) | The same parts, moved from the micro:bit's breadboard to the Pico's: that's the point of Weeks 3 and 4. |
| A colour screen | 1 per pair, and a spare: 7 | **Buy**: [not chosen yet](BOM.md#still-to-choose-not-costed) | Week 5, if that's the idea picked. |
| The club's Raspberry Pis | 1 per pair | **Ours** ([CUPBOARD](../../CUPBOARD.md#raspberry-pis-at-least-8)) | Only if a week needs something installed (Week 6's C, perhaps), and only when the club's Python course isn't using them. |

## From Blocks to Python's kit
| Item | Per pair | Notes |
|---|---|---|
| Optional: a **light strip** (M5Stack SK6812, 30 lights, with its JST lead), and 3 crocodile leads | A few, for the class | **Ours**: Blocks to Python's 7, kept whole ([its KIT](../1%20-%20Microbits%20-%20Blocks%20to%20Python/KIT.md); another club: on [its BOM](../1%20-%20Microbits%20-%20Blocks%20to%20Python/BOM.md)). For a More challenge in [Week 1 (30 lights on one pin)](tutorials/w1_challenges.md): clipped onto the pair's spare micro:bit (pin 1, 3V, GND), brightness 40 or less. |

## Assistant prep
- **Before Week 1:** fit hammer headers to pins 19 and 20 on every breakout, with the jig. Bent or snapped one? Snap a new pair off the header strip: the pack has plenty spare. Check every LED lights, and every button clicks.
- **Before Week 1, too:** split the big box of breadboard wires into a small bag per kit, a mix of every length.
- **Every week:** count the parts back into each box at the end. Top up LEDs, resistors and buttons from the spares.
- **Before Week 2:** check every screen's pin labels. If any are in a different order from the diagram (GND, VCC, SCL, SDA), mark them, and tell those pairs.
- **Before Week 3:** put MicroPython on every Pico, and check each one blinks from the web editor on a school laptop.
