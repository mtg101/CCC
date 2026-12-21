# Kit list: micro:bits: Python Robotics
A draft (13 December 2026; reworked 21 December 2026 for the Keyestudio robot), for the [course sketch](course_sketch.md). Everything the course uses, bought (**Buy**) or already ours (**Ours**). What we'd still buy, and what it costs: [BOM.md](BOM.md). Back to the [README](README.md).

Numbers assume a class of **12 students** (the most safeguarding allows) in **teams of 3**: 4 teams sharing **2 club robots**, 2 teams to a robot, plus **Kuro's own robot** as the teacher's demo and the spare (decided 21 December 2026: [how 2 robots work](BOM.md#how-2-robots-work-for-a-class-of-12)). No cameras and no grippers.

## Every week
| Item | How many | Notes |
|---|---|---|
| **Keyestudio Smart Robot Car (KS4036F)** | 2 | **Buy** ([Amazon](https://www.amazon.co.uk/dp/B0BY43BB3F), £27.99, 21 December 2026). Built once before the course (about 30 minutes each: [how](keyestudio_robot.md#build-it-about-half-an-hour)). 2 line sensors, an ultrasonic sensor, 2 light sensors, 2 coloured headlights, an infrared receiver and its remote, building-block holes. 3 AAA batteries each |
| Kuro's own Keyestudio robot | 1 | **Ours** (Kuro's; same link). The teacher's demo for each week's Start here step, and the spare |
| BBC micro:bit **V2** | 1 per team for the robot (4), plus 1 per team as a remote (4) | **Ours**, from the cupboard: 14 after Blocks to Python's order (see [CUPBOARD.md](../../CUPBOARD.md)); another club: [micro:bit V2 Go pack](https://thepihut.com/products/micro-bit-v2-go-starter-kit), £18 with its cable and battery pack, The Pi Hut, 14 December 2026. Teams swap their own micro:bit into the robot for their turn. The remote one is for radio control and debugging (a radio bridge) |
| Battery packs for the remotes | 4 | **Ours**: the micro:bit Go packs' |
| Micro-USB **data** cables | 1 per team + spares | **Ours.** To download to the team's micro:bit |
| Rechargeable AAA batteries | 3 per robot, plus a charged spare set for each (24 in the pack) | **Buy** (see the [BOM](BOM.md#click-to-buy)). Flat batteries end a class |
| A battery charger (AA or AAA, 4 at a time) | 1 | **Buy** (see the [BOM](BOM.md#click-to-buy)). Kuro charges the batteries at home the day before (decided 21 December 2026) |
| Laptops with Chrome or Edge | 1 per team (2 is better) | **Ours** (the school's). MicroPython on python.microbit.org (decided 21 December 2026), with our own driver for the robot ([robot.py](demos/robot.py)) |
| A floor area per robot | 2, plus a shared big map | Our classroom has room (21 December 2026). Marked out with masking tape. Robots on the floor, never on tables |

## The maps: draw your own
No printed mats: **teams draw their own maps**. It's cheaper, and much more fun: a city with roads, a maze, a race track, a delivery route.
| Item | How many | Notes |
|---|---|---|
| Big paper: a roll of lining paper | 1 roll, about 10 m | **Buy.** Each team gets a piece about 1 m long, taped to the floor. White, so the lines show up |
| Black insulating tape, 19 mm wide | 10 rolls | **Buy.** **For the lines robots follow**, and the tape program's strips. Line sensors need a wide, very black line: tape is more reliable than pen |
| Thick black markers (chisel tip) and coloured pens | 2 packs of markers, 1 tub of felt tips | **Buy.** For drawing buildings, parking bays and signs. Try a marker line too: does the robot see it? |
| Masking tape | 1 pack of 4 rolls | **Buy.** Sticking the maps down, and marking each robot's area |
| Small boxes, card and paper cups | a box of them | **Ours** (from the recycling). Walls, obstacles and "people" to avoid; a maze |

## Senses and things to sense
Everything the course senses is built into the robot or the micro:bit ([the list](BOM.md#the-senses-we-cover)).
| Item | How many | Notes |
|---|---|---|
| The robots' infrared remotes | 1 per robot (in the box) | Week 5: driving by remote, and how remotes work. Python needs Python Hackers' [ir.py](../2%20-%20Microbits%20-%20Python%20Hackers/drivers/ir.py) driver on pin 16 (to check on Kuro's robot) |
| A torch | the students' phones, or 2 cheap torches | **Ours.** Week 4's light sensors: follow a torch, hide from it |
| A plastic bottle, a cushion, foil, a sponge | a few | **Ours.** Which does the ultrasonic sensor see? |
| LEGO-style bricks and card | a handful | **Ours** (or the students' own). A face, a flag or a bulldozer blade on the building-block holes, for Week 5's robot pets |

- **Before Week 1:** build the 2 robots, check each drives, turns, sees a line and measures distance (with [check_robot.py](demos/check_robot.py)), and label the micro:bits and remotes with the team's number. Charge every battery.
- **Before each class:** Kuro charges the batteries at home, and puts a spare set by each robot.
- **Every week:** robots and batteries back in their box; flat batteries in the "to charge" bag.

## Not decided yet
How it runs (handouts or project teams) and funding: open questions in [PLAN.md](../../PLAN.md#microbit-3-python-robotics). Decided 21 December 2026: the Keyestudio robot, 2 for the club, no cameras, no drones, and micro:bit robots, not Pico ones.
