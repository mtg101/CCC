# Kit list: micro:bits: Python Robotics
A first draft (13 December 2026), for the [course sketch](course_sketch.md). Everything the course uses, bought or already ours (marked **Ours**). What we'd still buy, and the choices still open: [BOM.md](BOM.md). Back to the [README](README.md).

Numbers assume a class of **12 students** (the most safeguarding allows) in **teams of 3**, our first pick (14 December 2026): 4 teams, so **4 robots on the floor, 1 spare and 1 demo robot = 6 robots**. In **teams of 2** it's 6 teams and **8 robots**; in **teams of 4**, 3 teams and **5 robots**. Anything "per team" or "per robot" below scales the same way. (Costs for each: [BOM.md](BOM.md#at-a-glance-what-it-costs).) The cheapest: **1 robot for the whole class**, with one gripper and one camera, teams plugging in their own micro:bit for their turn ([how it works](BOM.md#the-cheapest-one-robot-for-the-whole-class)).

## Every week
| Item | How many | Notes |
|---|---|---|
| Robot buggy, with its micro:bit plugged in | 1 per team + 1 spare + 1 demo (6) | Our pick is DFRobot's Maqueen Plus V3 robot, AA version (see [BOM.md](BOM.md)), carrying one of our micro:bit V2s (V3 is the robot's version, not the micro:bit's): 5 line sensors, an 8 × 8 laser distance sensor and lights built in, and sockets for a camera. The demo one is the teacher's, for showing each week's Start here step. |
| BBC micro:bit **V2** | 1 per robot (6), plus 1 per team as a remote (4) | **Ours**, from the cupboard: 14 after Blocks to Python's order (see [CUPBOARD.md](../../CUPBOARD.md)); another club: [micro:bit V2 Go pack](https://thepihut.com/products/micro-bit-v2-go-starter-kit), £18 with its cable and battery pack, The Pi Hut, 14 December 2026. The remote one is for radio control and robots talking to each other. |
| Micro-USB **data** cables | 1 per team + spares | To download to the robot's micro:bit (it stays plugged into the robot). |
| Rechargeable AA batteries | 4 per robot, plus a full spare set per robot | Flat batteries end a class. Charged the day before, by a grown-up. |
| Laptops with Chrome or Edge | 1 per team (2 is better) | MakeCode, in Python. |
| A floor area per team | 4 | Marked out with masking tape, or a big sheet of paper. Robots on the floor, never on tables. |

## The maps: draw your own
No printed mats: **teams draw their own maps**. It's cheaper, and much more fun: a city with roads, a maze, a race track, a delivery route.
| Item | How many | Notes |
|---|---|---|
| Big paper: a roll of lining paper (or flip-chart sheets) | 1 roll, about 10 m | Each team gets a piece about 1 m long, taped to the floor. White, so the lines show up. |
| Black insulating tape, 19 mm wide | 10 rolls | **For the lines robots follow.** Line sensors need a wide, very black line: tape is more reliable than pen. |
| Rechargeable AA batteries and a battery charger (8 at a time) | 48 batteries (2 sets of 4 per robot), 1 charger | Charged the day before each class. |
| Thick black markers (chisel tip) and coloured pens | 2 packs of markers, 1 tub of felt tips | For drawing buildings, parking bays and signs. Try a marker line too: does the robot see it? |
| Masking tape | 1 pack of 4 rolls | Sticking the maps down, and marking each team's area. |
| Small boxes, card and paper cups | a box of them | Walls, obstacles, parcels and "people" to avoid. |

## Doing things (Week 5 and the missions)
| Item | How many | Notes |
|---|---|---|
| A gripper for the robot: a DFRobot Maqueen Mechanic kit (the Beetle) | 1 per robot (6) | Pick up and deliver; a lock on a parcel box. Its servo should run off the robot's batteries, so the micro:bit doesn't restart (to check: the V3's servo pins aren't documented). |
| Light things to carry: foam blocks, ping-pong balls, paper cups | a box | "Parcels" to pick up and deliver. |

## Senses: seeing, hearing, lidar
The robots' senses are the heart of the course (all of them: [The senses we cover](BOM.md#the-senses-we-cover)). Hearing (the micro:bit's microphone), feeling (its accelerometer) and direction (its compass) come free with the micro:bit; the laser distance sensor (lidar) and line sensors with the robot. (Sonar: the V3 has none, so borrow Python Hackers' distance sensors if we compare them.)

| Item | How many | Notes |
|---|---|---|
| An AI camera: **HuskyLens** (DFRobot SEN0305) | 1 per team (4) | On the robot from Week 4 on, for the AI-driven car and the missions. The spare and demo robots borrow one. |
| (The laser distance sensor, "lidar", is built into the Maqueen Plus V3) | | Which does it see: glass, a cushion, a thin chair leg? For a sonar-against-laser test, borrow Python Hackers' ultrasonic distance sensors (to decide). |
| Glass (a plastic bottle), a cushion, foil, a sponge | a few | For testing which sensor sees what. |
| Printed picture cards: traffic signs, coloured shapes, tags, and **printed** faces | 1 set per team | Made in-house. Faces are pictures only: never students' faces (see [safeguarding](course_sketch.md#safety-and-safeguarding-to-check-before-anythings-bought)). |

## Drones (only if we go with them)
| Item | How many | Notes |
|---|---|---|
| A drone: **Robolink CoDrone EDU**, our pick if we have drones (see [BOM.md](BOM.md#choosing-the-drone)), with its controller, 2 batteries, a charger, spare propellers and coloured landing pads | depends on the plan: see [BOM.md](BOM.md#how-many-of-everything) | With **propeller guards**, always. No camera: it senses with range sensors and a colour sensor. |
| A laptop per drone, set up beforehand | 1 per drone | Python and the CoDrone library, installed before class. The controller plugs into the laptop by USB. |
| A Power Pack (2 more batteries and a charger) | 1 per drone | Batteries fly a few minutes each, so 4 per drone. LiPo batteries: charged by a grown-up, in a LiPo bag, never left charging alone. |
| Spare propellers | a few sets | Propellers break in crashes. |
| A marked flying zone | 1 per drone flying | Tape on the floor; an assistant by each one. |

- **Before Week 1:** put a micro:bit in each robot, check every robot drives, turns and sees a line, and label robots and remotes with the team's number. Charge every battery.
- **Before each class:** charge the batteries (all 6 sets plus spares), and put a spare set in each team's box.
- **Before Week 4:** make the picture cards, fit the cameras, and teach each camera the colours and tags the page uses.
- **Every week:** robots and batteries back in their boxes; flat batteries in the "to charge" bag.

## Kuro's own robot, for learning and demos
Not the course's kit: one robot Kuro bought for himself (21 December 2026), to learn on and to show what a robot course could be ([his guide to it](keyestudio_car.md), [its demos](demos/README.md)).
| Item | How many | Notes |
|---|---|---|
| **Keyestudio Smart Robot Car (KS4036F)**, with its infrared remote | 1 | **Ours** (Kuro's). [Amazon](https://www.amazon.co.uk/dp/B0BY43BB3F), £27.99 on 21 December 2026. Takes 3 AAA batteries, and one of the club's micro:bit V2s |
| A second micro:bit with a battery pack | 1 | **Ours**, from the cupboard: the radio remote demo |

## Not decided yet
Drones, Pico robots instead of micro:bit ones, and the exact robot and camera are all open questions in [PLAN.md](../../PLAN.md#microbit-3-python-robotics).
