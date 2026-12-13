# Shopping list (BOM): micro:bits: Python Robotics
**A first draft (13 December 2026): nothing's agreed or bought.** Robots aren't covered by the kit agreement for the first two micro:bit courses, so this goes to the Club Manager first (see [PLAN.md](../../PLAN.md#microbit-3-python-robotics)). What each thing is for: [KIT.md](KIT.md). Back to the [README](README.md).

Prices are from a web search on 13 December 2026, including VAT. Some items were **sold out**, and some are guesses ("to check"): **check every one** before ordering, and ask for a little more than the total.

**Every setup has cameras and sensors.** Robots and drones that see, hear, echo-locate and measure with lasers are the point of the course: see [The senses we cover](#the-senses-we-cover).

## At a glance: what it costs
Rough totals for a class of 12, rounded. Each includes everything that setup needs from the [shopping list](#the-shopping-list) below, with a camera and a laser distance sensor for every team's robot.

| Setup | Teams of 2 | Teams of 3 | Teams of 4 |
|---|---|---|---|
| **Robots only** (Maqueen Plus V2) | £1,050 | **£750** | £620 |
| Robots only, cheaper (:MOVE Motor, if a camera and sensor fit it) | £900 | £650 | £530 |
| Drones only (Tello EDU) | £1,500 | £1,150 | £950 |
| **Half robots, half drones, teams swapping** | £1,550 | **£1,200** | £1,200 |
| A robot **and** a drone per team, working together | £2,500 | £1,850 | £1,550 |

**What we think:**
- **Robots only:** teams of 3, about £750. Every team has a robot with its own camera and laser sensor.
- **With drones:** half and half, swapping, in teams of 3, about £1,200. Every team gets both, and only half the drones fly at once. The spare robot and drone can still do a "both at once" Week 6 mission.
- **Either way, buy one first** (a robot with its camera and sensor, and a drone if we're doing drones) and try them before buying a class set.

## The senses we cover
| Sense | On the robot | On the drone |
|---|---|---|
| **Seeing** (AI) | HuskyLens camera: colours, tags, lines, objects, printed faces; train it on new things | Tello's camera, sent to Python on the laptop: find a colour or a printed face, then steer towards it |
| **Hearing** | The micro:bit's microphone: clap to start, stop when it's loud, a robot pet that hears its name (a loud one) | Not really: the propellers are too loud (a good thing to find out) |
| **Echo-location** (sonar, like bats) | The ultrasonic distance sensor: stop before walls | (none) |
| **Lidar** (laser distance) | A laser time-of-flight sensor: compare it with sonar on the same wall, glass and a cushion | Tello's downward laser: how high am I? |
| **Following lines** | Line sensors underneath | Mission pads: printed mats it recognises from above |
| **Feeling** | The micro:bit's accelerometer: did I bump something, am I tipped over? | Its tilt sensors keep it level |
| **Direction** | The micro:bit's compass | Which way it's facing |
| **Talking to each other** | micro:bit radio: remotes, robots that follow each other | WiFi to the laptop |

## How many of everything
A class of 12, with a **spare and a demo** of each kind of machine. Every robot team gets a camera and a laser sensor (spares and the demo don't need their own: they borrow).

| Teams of | Teams | Robots only | Half and half | Robot and drone each |
|---|---|---|---|---|
| **2** | 6 | 8 robots, 6 cameras | 5 robots, 3 cameras, 5 drones | 8 robots, 6 cameras, 8 drones |
| **3** | 4 | 6 robots, 4 cameras | 4 robots, 2 cameras, 4 drones | 6 robots, 4 cameras, 6 drones |
| **4** | 3 | 5 robots, 3 cameras | 4 robots, 2 cameras, 4 drones | 5 robots, 3 cameras, 5 drones |

- **micro:bits:** one in each robot, plus one remote per robot team. That's 14, 10 or 8 for robots only (we'll have **14**: see [CUPBOARD.md](../../CUPBOARD.md)), and fewer for half and half. Tello drones don't use micro:bits.
- **Laptops:** each drone is flown from a laptop (see [Choosing the drone](#choosing-the-drone)).

**Which team size?**
- **Teams of 2:** everyone gets their hands on the robot and the code. It costs the most, and uses every micro:bit.
- **Teams of 3:** about three quarters of the cost. Still busy: one codes, one drives and tests, one keeps the test table and the map, swapping each challenge.
- **Teams of 4:** the cheapest, but students wait more. Needs jobs that swap (coder, tester, map-maker, recorder) and two laptops per team. The closest to the [Gatchaman teams](course_sketch.md#two-ways-to-run-it).

## The shopping list
Quantities for robots only. For half and half, use the [How many](#how-many-of-everything) numbers. Buy section 1 and 2, then 3 if we're doing drones.

### 1. Every class: batteries and maps
| Item | Teams of 2 | Teams of 3 | Teams of 4 | Cost | Notes |
|---|---|---|---|---|---|
| Rechargeable AA batteries (NiMH) | 64 | 48 | 40 | **£40 to £60** (to check) | 2 sets per robot, so a flat set swaps straight out. Check how many each robot takes. |
| AA battery chargers, 8 bays or more | 2 | 2 | 2 | **about £30** (to check) | |
| Lining paper roll, about 10 m | 1 | 1 | 1 | **about £5** (to check) | Teams draw their own maps on it: no printed mats. |
| Black insulating tape, 19 mm | 10 rolls | 8 rolls | 6 rolls | **about £8** (to check) | The lines the robots follow. |
| Chisel-tip black markers, coloured pens, masking tape | a pack each | | | **about £15** (to check) | Drawing the maps, sticking them down. |

### 2. Robots, cameras and sensors
| Item | Teams of 2 | Teams of 3 | Teams of 4 | Each | Cost |
|---|---|---|---|---|---|
| [DFRobot Maqueen Plus V2](https://thepihut.com/products/micro-maqueen-plus-v2-aa-battery-advanced-stem-education-robot-for-micro-bit) (line sensors, sonar, lights) | 8 | 6 | 5 | about £48 (The Pi Hut, sold out; RS about £47.54) | **£384 / £288 / £240** |
| A gripper for it (DFRobot's Maqueen Mechanic kits) | 8 | 6 | 5 | about £15 (to check) | **£120 / £90 / £75** |
| HuskyLens AI camera (micro:bit study pack) | 6 | 4 | 3 | £54.58 (RS) | **£327 / £218 / £164** |
| Laser distance (time-of-flight) sensor, plug-in, with a MakeCode extension | 6 | 4 | 3 | about £15 (to find) | **£90 / £60 / £45** |

- **The laser sensor is still to find:** it must plug in (no soldering), fit the robot's sensor sockets, and have a MakeCode extension. Bare VL53L0X boards (£4 to £17) need wiring and code we'd have to check.
- **The newer HuskyLens 2** is £86.30 (The Pi Hut, sold out).
- **Cheaper with the :MOVE Motor** (£34.50, with a £9.90 Klaw gripper), but only if a camera and laser sensor fit it: it doesn't have the Maqueen's sockets for extra sensors (to check). Other robots: [Choosing the robot](#choosing-the-robot).

### 3. Drones (if we're doing drones)
| Item | How many | Each | Cost |
|---|---|---|---|
| [Ryze Tello EDU](https://www.dronesdirect.co.uk/p/telloedu/dji-tello-edu-drone) (camera, laser height sensor, mission pads, propeller guards) | see [How many](#how-many-of-everything) | about £138 to £155 | |
| 2 spare batteries and spare propellers | per drone | about £40 (to check) | |
| **A drone with its spares** | | **about £185** | 4 drones about £740; 6 about £1,110; 8 about £1,480 |

Also needed: **a room to fly in** (a hall, or a cleared, marked-off area with nothing breakable), and laptops set up for flying (see below).

## Choosing the robot
| Robot | Each | Built in | Extra sensors? | Notes |
|---|---|---|---|---|
| **[DFRobot Maqueen Plus V2](https://thepihut.com/products/micro-maqueen-plus-v2-aa-battery-advanced-stem-education-robot-for-micro-bit)** (front-runner) | about £48 (sold out at The Pi Hut; RS about £47.54) | Line sensors, ultrasonic sensor (check it's included), lights | **Yes:** made to take a HuskyLens, with sockets for more sensors | Gripper kits from DFRobot. AA or 18650 versions: get AA. |
| [Kitronik :MOVE Motor](https://kitronik.co.uk/products/5683-move-motor-for-the-bbc-micro-bit) | £34.50 (The Pi Hut); £33.60 from Kitronik | Line sensors, ultrasonic sensor, 4 colour lights, buzzer | To check: maybe not | UK maker, like the rest of our kit. The cheap **Klaw** gripper fits it (check it's still made). Great if a camera fits. |
| [Elecfreaks Smart Cutebot](https://thepihut.com/products/micro-bit-smart-cutebot) | £29 (The Pi Hut, 12 in stock) | Line sensors, headlights; a socket for an ultrasonic sensor | To check | Cheapest. Check what's included. |
| [Elecfreaks Smart Cutebot Pro](https://thepihut.com/products/smart-cutebot-pro-for-micro-bit) | £67.10 (The Pi Hut) | More sensors, encoders for exact distances | To check | Probably too dear, and lithium batteries need more care. |

## Choosing the drone
Drones cost **three or four times as much as a robot**, and a crash costs propellers, batteries and sometimes a motor.

| Drone | Each | Coded with | Senses | Notes |
|---|---|---|---|---|
| **[Ryze Tello EDU](https://www.dronesdirect.co.uk/p/telloedu/dji-tello-edu-drone)** (front-runner) | about £138 to £155 | Python (or Scratch) on a laptop, over the drone's WiFi | **A camera Python can use**, a downward laser for height, mission pads | The only one whose camera our code can use: students' Python sees the picture and steers. Ready to fly, very stable. **To check:** it's still made; the laptop joins the drone's WiFi, so it loses the internet while flying; and Python plus its drone and camera libraries must be installed on the laptops beforehand. |
| [Robolink CoDrone EDU](https://uk.robotshop.com/products/codrone-edu) | about £200 to £240 | Python or Blockly on a laptop, through its controller | Front and downward lasers, colour sensors underneath (only when landed). **No camera** | Lidar, but no seeing. The dearest. |
| [MakeKit Air:bit 2](https://uk.robotshop.com/products/airbit-2-programmable-drone-kit-w-2x-microbit) | £106 without micro:bits (RobotShop) | A micro:bit in MakeCode, flown with a second micro:bit | Its optional WiFi camera only sends video to a phone: **code can't see**. A socket for sensors (which ones work: to check) | The best fit with micro:bits (same editor, same radio), and students build it (check: no soldering). Doesn't give us seeing. |

**Three ways to use drones** (more in the [course sketch](course_sketch.md#the-six-weeks-a-sketch)):
- **Drones instead of robots:** the dearest per team, and a lot of drones in one room.
- **Half and half, swapping:** half the teams fly while half drive, swapping every other week (or halfway). Fewer drones in the air at once.
- **Both at once:** each team's robot and drone work together: a mission pad on the robot's back so the drone can follow it, or the drone scouts the map and the team tells the robot where to go.

## Already in the cupboard
- **micro:bits:** 14 after Blocks to Python's order (see [CUPBOARD.md](../../CUPBOARD.md)).
- USB data cables and laptops.
- The Pico kits stay whole (see the Pico robots question in PLAN).
- **Not needed:** printed mats (teams draw their own), and a separate servo for a lock box (the gripper's servo can be the lock, on a parcel box riding on the robot).

## To do
- [ ] Check every price and stock (the Maqueen Plus V2 was sold out at The Pi Hut).
- [ ] Check the Maqueen Plus V2 comes with its ultrasonic sensor, and price its gripper.
- [ ] Find a plug-in laser distance sensor with a MakeCode extension that fits the robot.
- [ ] Check whether a HuskyLens and a laser sensor fit the :MOVE Motor (the cheaper robot).
- [ ] If drones: check the Tello EDU is still made, and that our laptops can run Python with its libraries and fly it.
- [ ] Decide the team size, and whether to have drones.
- [ ] Price the batteries, chargers and stationery properly.
- [ ] Buy **one** robot with its camera and sensor (and one drone, if we're doing drones) to try, before a class set.
- [ ] Take the total to the Club Manager.
