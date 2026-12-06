# Kit list: Intro to micro:bit
Back to the [course plan](README.md). What we still need to buy, with costs: [BOM.md](BOM.md) (draft until the 6-week plan is agreed).

**Reusable with the club's Raspberry Pi Picos:** apart from the micro:bit breakouts, everything here (breadboards, LEDs, resistors, buttons, jumper wires, crocodile clips, LED strips) works with a Pico too. Like the micro:bit, the Pico runs at 3.3 V, so the same resistors are right.

Numbers assume a class of about **12 students**. Weeks 1–5 work best with one micro:bit each. Week 6 is in pairs. Check the club cupboard first: we already have micro:bits from the November course.

## Every week
| Item | How many | Notes |
|---|---|---|
| BBC micro:bit, ideally **V2** | 1 per student + 2 spare | V2 has a speaker, microphone and touch logo. To spot one: there's a speaker (small black square) on the back, and the gold logo on the front is a touch button. |
| Micro-USB **data** cable | 1 per micro:bit + spares | Charge-only cables look identical and won't download. Test them all before week 1 and label the good ones. |
| Battery pack (2 × AAA, JST plug) | 1 per micro:bit | Needed from week 2 for shaking, step counting and radio games. Usually in micro:bit "Go" kits. |
| AAA batteries | 2 per pack + a spare set | Rechargeables are fine. Switch packs off at the end of class! |
| Laptops with Chrome or Edge | 1 per student | Chrome/Edge lets MakeCode download straight to the micro:bit (WebUSB). Load https://makecode.microbit.org/ before class. |
| Projector or big screen | 1 | For the student page link and this week's quick win, so students can start as they arrive. |

## If we only have micro:bit V1s
Everything works except the V2-only tutorials (Clap Lights, Pet Hamster, Countdown, Morse Chat). For sound on a V1:
| Item | How many | Notes |
|---|---|---|
| Wired headphones or a small piezo buzzer | 1 per student | Connect to pin 0 and GND. Without them, play sounds in the MakeCode simulator: it uses the laptop's speakers. |
| Crocodile clip leads | 2 per student | Already needed for Week 6. |

## Week 3: Sensors
| Item | How many | Notes |
|---|---|---|
| Fridge magnets | 2 or 3 | For the Magic Button Trick tutorial (the compass sensor feels the magnet). Any small magnet will do. |

## Week 5: Radio
| Item | How many | Notes |
|---|---|---|
| Sticky notes + marker | 1 pad | Write each table's radio group number. Stops the class flooding each other's micro:bits. |
| 1 helper micro:bit | 1 | For the whole-class "now!" game at the end. |

## Week 6: Traffic lights and tree lights (per pair, so 6 sets for 12 students)
No kit, or not enough? The [Game Arcade backup class](README.md#week-6-backup-game-arcade-no-kit-needed) needs only the every-week items above.

| Item | Per pair | For 6 pairs | Notes |
|---|---|---|---|
| [Kitronik 5609 prototyping system](https://kitronik.co.uk/products/5609-prototyping-system-for-the-bbc-microbit) | 1 | 6 | An edge-connector breakout and a half-size breadboard on one base. The micro:bit plugs in and lies flat, and there's nothing to solder. (Pins 19 and 20 have no header fitted, but traffic lights don't need them.) |
| 5 mm LEDs: red, yellow/amber, green | 1 of each | 6 of each | Buy plenty extra: they go missing and get bent. |
| Resistors, 220 Ω | 3 | 18 | 100–330 Ω all fine at the micro:bit's 3 V. From the [Kitronik resistor kit](https://kitronik.co.uk/products/2302-resistor-kit) (see [BOM.md](BOM.md)). |
| Jumper wires | 4 | (with the 5609) | 2 for Step 1, 2 more for Step 2. Each 5609 comes with 10 male-to-male and 10 male-to-female. Male-to-female go from the breakout's pins to the breadboard (if its pins are male: check on Russell's board); male-to-male join breadboard holes. |
| WS2812 (NeoPixel) strip piece, about 10 lights, with a 3-pin strip-to-wire clip | 1 | 6 | For the tree lights, after the traffic lights. Cut from 1 m strips (see [BOM.md](BOM.md)). How it's wired and powered in class is still to be tested. |
| Resistor, 470 Ω | 1 | 6 | In the strip's data wire. From the resistor kit. |
| Crocodile clip leads | 4 | 24 | 3 to connect the strip piece (data, GND, power), plus a spare. Handy for testing anything. |
| Small pot or bag | 1 | 6 | Keeps LEDs and resistors off the floor. |

### Nice to have (Week 6 stretch)
| Item | How many | Notes |
|---|---|---|
| Plug-in traffic light boards (e.g. Kitronik's STOP:bit) | 2–3 | A no-wiring backup for anyone who can't get the breadboard working in time. |

### Helper prep before week 6
- Build one finished set of traffic lights to show at the start.

## Where to buy
Check the cupboard first, then:
- Kitronik: https://kitronik.co.uk/collections/coding/microbit-and-accessories/accessories-for-the-bbc-micro-bit
- The Pi Hut: https://thepihut.com/collections/micro-bit-kits-bundles
- LEDs, resistors, breadboards and leads are cheapest as mixed "starter electronics" packs.
