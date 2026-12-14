# Kit list: micro:bits: Python Robotics
A first draft (13 December 2026), for the [course sketch](course_sketch.md). What it costs, and the choices still open: [BOM.md](BOM.md). Back to the [README](README.md).

Numbers assume a class of **12 students** (the most safeguarding allows) in **teams of 2**: 6 teams, so **6 robots on the floor, 1 spare and 1 demo robot = 8 robots**. In **teams of 3** it's 4 teams and **6 robots**; in **teams of 4**, 3 teams and **5 robots**. Anything "per team" or "per robot" below scales the same way. (Costs for each: [BOM.md](BOM.md#at-a-glance-what-it-costs).)

## Every week
| Item | How many | Notes |
|---|---|---|
| Robot buggy, with its micro:bit plugged in | 1 per team + 1 spare + 1 demo (8) | The front-runner is DFRobot's Maqueen Plus V2 (see [BOM.md](BOM.md)): line sensors, an ultrasonic (sonar) sensor and lights built in, and sockets for a camera and more sensors. The demo one is the teacher's, for showing each week's Start here step. |
| BBC micro:bit **V2** | 1 per robot (8), plus 1 per team as a remote (6) | From the cupboard: 14 after Blocks to Python's order (see [CUPBOARD.md](../../CUPBOARD.md)). The remote one is for radio control and robots talking to each other. |
| Micro-USB **data** cables | 1 per team + spares | To download to the robot's micro:bit (it stays plugged into the robot). |
| Rechargeable AA batteries | 4 per robot, plus a full spare set per robot | Flat batteries end a class. Charged the day before, by a grown-up. |
| Laptops with Chrome or Edge | 1 per team (2 is better) | MakeCode, in Python. |
| A floor area per team | 6 | Marked out with masking tape, or a big sheet of paper. Robots on the floor, never on tables. |

## The maps: draw your own
No printed mats: **teams draw their own maps**. It's cheaper, and much more fun: a city with roads, a maze, a race track, a delivery route.
| Item | How many | Notes |
|---|---|---|
| Big paper: a roll of lining paper (or flip-chart sheets) | 1 roll, about 10 m | Each team gets a piece about 1 m long, taped to the floor. White, so the lines show up. |
| Black insulating tape, 19 mm wide | 10 rolls | **For the lines robots follow.** Line sensors need a wide, very black line: tape is more reliable than pen. |
| Thick black markers (chisel tip) and coloured pens | 1 pack each | For drawing buildings, parking bays and signs. Try a marker line too: does the robot see it? |
| Masking tape | 2 rolls | Sticking the maps down, and marking each team's area. |
| Small boxes, card and paper cups | a box of them | Walls, obstacles, parcels and "people" to avoid. |

## Doing things (Week 5 and the missions)
| Item | How many | Notes |
|---|---|---|
| A gripper for the robot (for the Maqueen, one of DFRobot's Mechanic kits) | 1 per robot (8) | Pick up and deliver; a lock on a parcel box. Its servo is powered by the robot's batteries, so the micro:bit doesn't restart. |
| Light things to carry: foam blocks, ping-pong balls, paper cups | a box | "Parcels" to pick up and deliver. |

## Senses: seeing, hearing, sonar, lidar
The robots' senses are the heart of the course (all of them: [The senses we cover](BOM.md#the-senses-we-cover)). Hearing (the micro:bit's microphone), feeling (its accelerometer) and direction (its compass) come free with the micro:bit; sonar and line sensors with the robot.

| Item | How many | Notes |
|---|---|---|
| An AI camera (front-runner: **HuskyLens**) | 1 per team (6) | On the robot from Week 4 on, for the AI-driven car and the missions. The spare and demo robots borrow one. |
| A laser distance (time-of-flight, "lidar") sensor | 1 per team (6) | Plugs into the robot. Compare it with the sonar: which one sees glass, a cushion, a thin chair leg? **Still to find** one with a MakeCode extension. |
| Glass (a plastic bottle), a cushion, foil, a sponge | a few | For testing which sensor sees what. |
| Printed picture cards: traffic signs, coloured shapes, tags, and **printed** faces | 1 set per team | Made in-house. Faces are pictures only: never students' faces (see [safeguarding](course_sketch.md#safety-and-safeguarding-to-check-before-anythings-bought)). |

## Drones (only if we go with them)
| Item | How many | Notes |
|---|---|---|
| A drone (front-runner was the **Tello EDU**: a camera Python can use, a laser height sensor, mission pads; but it's discontinued, see [BOM.md](BOM.md#choosing-the-drone)) | depends on the plan: see [BOM.md](BOM.md#how-many-of-everything) | With **propeller guards**, always. |
| A laptop per drone, set up beforehand | 1 per drone | Python plus the drone and camera libraries, installed before class. It joins the drone's WiFi, so no internet while flying. |
| Mission pads | come with the drone | Printed mats it recognises from above. |
| Spare batteries and propellers | a spares kit per drone | Propellers break in crashes. Batteries fly a few minutes each. |
| Multi-charger for the drone batteries | 1 or 2 | LiPo batteries: charged by a grown-up, in a LiPo bag, never left charging alone. |
| A marked flying zone | 1 per drone flying | Tape on the floor; an assistant by each one. |

- **Before Week 1:** put a micro:bit in each robot, check every robot drives, turns and sees a line, and label robots and remotes with the team's number. Charge every battery.
- **Before each class:** charge the batteries (all 8 sets plus spares), and put a spare set in each team's box.
- **Before Week 4:** make the picture cards, fit the cameras, and teach each camera the colours and tags the page uses.
- **Every week:** robots and batteries back in their boxes; flat batteries in the "to charge" bag.

## Not decided yet
Drones, Pico robots instead of micro:bit ones, and the exact robot and camera are all open questions in [PLAN.md](../../PLAN.md#microbit-3-python-robotics).
