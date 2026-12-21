# micro:bit robots: the basics
What a teacher or assistant needs to know about micro:bit robots before playing with one, written 21 December 2026, when Kuro bought his first one. Back to the [README](README.md) · The robot lessons: [Python Hackers' Weeks 3 and 4](../2%20-%20Microbits%20-%20Python%20Hackers/week_3.md).

## What a micro:bit robot is
**There isn't one micro:bit robot:** there are dozens, from different makers (DFRobot, Elecfreaks, Kitronik, 4tronix, Yahboom and more), each with its own MakeCode extension and its own way of driving the motors and reading the sensors, so code written for one won't run on another. A class set has to be all the same model. "V3" in Maqueen Plus V3 is that robot's version, nothing to do with the micro:bit's own V1 and V2 (ours are V2s).

Each is a small two-wheeled buggy with a slot the micro:bit plugs into. The **micro:bit is the brain**; the robot is the body:
- **Two motors**, one per wheel, plus a little ball or skid at the front or back to balance on.
- **A battery box** (AA batteries, or one big 18650 rechargeable on some robots). The robot powers the micro:bit, so no USB lead once it's running.
- **A board** that drives the motors (the micro:bit's pins are far too weak to run a motor directly) and carries the sensors and lights.
- **No micro:bit in the box:** you use one of the club's. You write the code on a laptop, download it to the micro:bit, then plug the micro:bit into the robot and switch it on.

## How it follows a map you draw
This is line following, and it's simpler than it looks: **the robot doesn't see the map, it follows a dark line.**
- Underneath, the robot has **line sensors**: each shines invisible infrared light at the floor and measures how much bounces back. White paper bounces lots back, a black line very little. So each sensor only ever says "on the line" or "off the line" (or a number from light to dark).
- **The code does the steering.** With two sensors: both on the line, go straight; only the left one, turn left; only the right one, turn right. That's the wobbly version, and it really works. The smooth version turns more the further off the line it is: a challenge in [Python Hackers' Week 4](../2%20-%20Microbits%20-%20Python%20Hackers/tutorials/w4_challenges.md).
- **More sensors, more tricks:** the Maqueen Plus V3 has 5, so it can tell a straight road from a junction or a T, and choose which way to go (turn left at the second junction).
- **What makes a good line:** thick (black PVC tape is 19 mm: about right), **matte** black on white or light paper, smooth curves rather than sharp corners at first. Some black markers are invisible to infrared, and shiny tape can fool the sensors too, so test our tape and markers before class (step 3 of [what to try](#playing-with-your-first-robot-what-to-try)).
- **Calibrate in the room you'll use:** strong sunlight and different floors change the readings. The Maqueen Plus V3 has a calibration button for it.
- **Not to be confused with Ozobots,** the tiny toy robots that read coloured codes drawn with special pens: those aren't micro:bit robots. Ours can read strips of black tape instead, like a barcode (the [tape program](demos/tape_program.py)).

## How it moves
- **It steers like a tank:** both wheels forward goes straight, one faster than the other curves, one forward and one back spins on the spot. There's no steering wheel.
- **Moving by time drifts:** "forward for 1 second" goes further with fresh batteries than flat ones, and the two motors are never quite the same, so it veers. That's why the square isn't square (Week 1's calibrating).
- **Encoders fix most of that:** sensors on the wheels that count how far each one has turned, so the code can say "drive 20 cm" or "turn 90°" and keep both wheels even. The Maqueen Plus V3 has them; cheaper robots usually don't.
- **Speed is a number** (say 0 to 255), and slow is your friend: a slow robot follows lines better and crashes less.

## What else it can sense and do
- **Distance:** an ultrasonic sensor (two "eyes": a sound pulse, timed like a bat), or on the Maqueen Plus V3 a **laser** one (an 8 × 8 grid of distances, a little lidar). Stop before the wall, follow your hand.
- **The micro:bit's own senses still work:** buttons, the microphone (clap to start), the accelerometer (did it bump something?), the compass, the light level, radio (steer it from a second micro:bit as a remote).
- **Lights and sound:** coloured LEDs on the robot, and the micro:bit's speaker.
- **Add-ons** plug into sockets on the robot: an **AI camera** (the HuskyLens learns colours, tags, lines, objects and faces) on an I2C socket, and **servos** (motors that turn to an angle) for a gripper or a latch. Which add-ons fit is a big difference between robots. Ours, the Keyestudio, takes neither, and the course doesn't need them (decided 21 December 2026: no cameras).

## How you code it
- **MakeCode:** each robot has an **extension** (in MakeCode, Extensions, search the maker's name: "dfrobot" for the Maqueen) that adds blocks like "motor left forward speed 100" and "line sensor L1". MakeCode's Python tab shows the same code in Python. This is what every maker supports and documents.
- **MicroPython on python.microbit.org** (what Blocks to Python and Python Hackers end with) is thinner: makers' examples are almost all MakeCode, and python.microbit.org can't load MakeCode extensions. Instead, a driver is a `.py` file added to the project, as Python Hackers does with its own drivers. Keyestudio's own Python for our robot is for the Mu editor and has no licence, so we wrote our own driver, [robot.py](../2%20-%20Microbits%20-%20Python%20Hackers/drivers/robot.py), from their guide. Decided 21 December 2026: the course uses python.microbit.org, with that driver.
- **The loop is sense, think, act,** many times a second: read the sensors, decide with `if`, set the motors. Python Hackers' Week 3 has [a picture of it](../2%20-%20Microbits%20-%20Python%20Hackers/week_3.md).

## Debugging a robot
Our other courses debug on the laptop (the simulator, `print`). A robot is harder: it's moving, and away from the laptop.
- **The simulator doesn't do robots:** MakeCode's simulator shows the micro:bit, but robot extensions mostly show nothing, so robot code is tested on the robot. (Our code tests could check it compiles, not that it drives.)
- **Wheels up, on a lead:** stand the robot on a box with its wheels in the air, USB lead in the micro:bit while it sits in the robot, and `print` the sensor readings to the laptop. Good for "what does the line sensor actually read?"
- **A radio bridge (the best way):** the robot's micro:bit sends its readings by radio, and a second micro:bit on the laptop's USB lead prints whatever it hears. It works while the robot drives, in MakeCode and in MicroPython. The same second micro:bit can be the remote control.
- **Bluetooth, in theory:** the micro:bit has Bluetooth, and MakeCode's Bluetooth extension can send messages to a phone or tablet app. But in MakeCode **Bluetooth and radio can't be used in the same program**, it needs pairing (fiddly with 4 teams in a room), and as far as we know MicroPython on the micro:bit has no Bluetooth at all. Radio is simpler.
- **The robot's own lights and screen:** show the robot's mode on the micro:bit's screen, or a coloured LED per decision ("I think I'm left of the line"). Cheap and instant.
- **Log the journey:** the micro:bit V2 can log readings while it drives, then you look at them afterwards (the data log in MakeCode, `log` in MicroPython).
- **Radio groups:** every team's robot and remote need their own radio group, or one team's remote drives another team's robot (and one team's bridge prints another's readings).

## Batteries and gotchas
- **Flat batteries cause strange bugs:** a robot that turns less, stalls, or makes the micro:bit restart. Rechargeable batteries (NiMH: AAA for our robot) and a charger, with a charged spare set.
- **Servos and motors draw a lot of power;** that's why the robot has its own batteries rather than running off the micro:bit.
- **Robots run off tables.** Test on the floor, or on a table with a person ready to catch.
- **Check the switch, then the micro:bit's way round** in the slot (the robot shows which way the screen faces).
- **"Is it the code, the robot or the floor?"** Slippery floors, carpet, and a sensor reading the floor's pattern as a line all look like bugs.

## The robots on the market (roughly)
| Robot | Maker | For us? |
|---|---|---|
| **Maqueen Plus V3** (AA) | DFRobot | Our first class pick, ruled out on 21 December 2026 for cost (£69.60 at The Pi Hut, 14 December 2026): 5 line sensors, laser distance, encoders, sockets for the HuskyLens camera (the same maker) |
| **Smart Cutebot Pro** | Elecfreaks | £67.10: encoders, 4 servo ports, 2 I2C ports, but an 18650 battery |
| **Maqueen Lite V5** | DFRobot | A cheap one to play with (about £30.52 at DigiKey; sold out at The Pi Hut on 21 December 2026): 3 line sensors, ultrasonic, a line-following map in the box, coloured lights, a buzzer, an infrared receiver, 2 servo ports and I2C sockets. No encoders or laser |
| **Smart Robot Car (KS4036F)** | Keyestudio | **The one Kuro bought, and the course's robot** (2 for the club: decided 21 December 2026; £27.99 on Amazon): line following, ultrasonic, light sensors, an infrared remote, coloured lights, LEGO-style holes; 3 AAA batteries; you build it |
| **Smart Cutebot** | Elecfreaks | The cheapest (about £24 at RS): 2 line sensors, ultrasonic, coloured headlights, 2 servo ports and an I2C socket. Fine for moving and lines |
| **:MOVE Motor**, **:MOVE mini** | Kitronik | Sturdy, with a pen holder for drawing; no socket for a camera |

Why the club uses the Keyestudio and not the pricier ones: [below](#ruled-out-for-the-club-a-robot-per-team-cameras-and-grippers-21-december-2026).

### By budget (one robot to learn on, 21 December 2026)
Prices are from search results on 21 December 2026, not checked on the shops' pages; none includes a micro:bit (use the club's) or batteries.

| Up to | Robot | About | What it adds |
|---|---|---|---|
| **£50** | [Keyestudio Smart Robot Car (KS4036F)](https://wiki.keyestudio.com/KS4036F_Keyestudio_Micro:bit_Smart_Robot_Car_(without_microbit)) (Amazon) | £27.99 | **The one Kuro bought:** lines, ultrasonic, light sensors, infrared remote, coloured lights, LEGO-style holes. **The course's robot** |
| | [Maqueen Lite V5](https://www.digikey.co.uk/en/products/detail/dfrobot/MBT0046/27526963) (DigiKey) | £30.52 | Our first choice (sold out at The Pi Hut): lines (3 sensors, map in the box), ultrasonic, lights, buzzer, infrared remote, servo and I2C sockets |
| | [Smart Cutebot](https://uk.rs-online.com/web/p/bbc-micro-bit-add-ons/2233952) (RS) | £24.18 | The cheapest: 2 line sensors, ultrasonic, headlights, servo and I2C sockets |
| | [Kitronik :MOVE Motor](https://uk.rs-online.com/web/p/bbc-micro-bit-add-ons/2048249) (RS) | £37.25 | Sturdy, with a pen holder for drawing, but no camera socket |
| **£100** | [Maqueen Plus V3](https://thepihut.com/products/maqueen-plus-v3-advanced-matrix-laser-navigation-stem-robot-for-competitions-aa-battery) (The Pi Hut) | £69.60 | Encoders (accurate moves), 5 line sensors, the laser distance grid (our first class pick, ruled out) |
| | [Smart Cutebot Pro](https://thepihut.com/products/smart-cutebot-pro-for-micro-bit) (The Pi Hut) | £67.10 | Encoders, 4 line sensors, 4 servo ports, 2 I2C; an 18650 battery |
| | [MeArm robot arm for micro:bit](https://thepihut.com/products/mearm-robot-arm-kit-for-micro-bit) (The Pi Hut) | £70 | Not a robot: a 4-servo arm you build, to pick things up |
| | Maqueen Lite V5 + [HuskyLens](https://uk.rs-online.com/web/p/stem-electronic-components/2049898) | about £86 | The cheap robot with the AI camera (check the camera fits it first) |
| **£150** | Maqueen Plus V3 + HuskyLens + [gripper](https://thepihut.com/products/micro-maqueen-mechanic-beetle) | about £140 | The robot, camera and gripper of our first class pick (ruled out) |
| | [4tronix M.A.R.S. Rover](https://shop.pimoroni.com/products/m-a-r-s-rover-robot) (Pimoroni) | £122.50 | A six-wheeled Mars rover you build (screws, no soldering): steering wheels, a mast that turns, ultrasonic, lights |
| | [Elecfreaks Nezha Inventor's Kit](https://uk.robotshop.com/products/nezha-inventors-kit-microbit-w-o-microbit) (RobotShop UK) | £137.54 | LEGO-compatible: motors, servos and sensors to build many different robots |
| **£250** | [Elecfreaks Space Science Kit](https://thepihut.com/products/elecfreaks-micro-bit-space-science-kit) (The Pi Hut) | £211.90 | LEGO-compatible space builds (a rover and more) from Elecfreaks' Nezha Pro range |

Over budget: Elecfreaks' XGO robot dog for micro:bit (about £352 at RobotShop UK).

## Playing with your first robot: what to try
**Decided 21 December 2026: just for fun first.** Kuro bought a [Keyestudio Smart Robot Car (KS4036F)](https://wiki.keyestudio.com/KS4036F_Keyestudio_Micro:bit_Smart_Robot_Car_(without_microbit)) (his beginner's guide to it: [Kuro's Keyestudio robot](keyestudio_robot.md)) (Amazon, £27.99, plus 3 AAA batteries and one of the club's micro:bits; you build it first, and its tutorials are at [fs.keyestudio.com/KS4036F](https://fs.keyestudio.com/KS4036F)) to play with, and it became the course's robot (2 for the club, decided 21 December 2026). It's also Blocks to Python's **Week 6 robot demo** (following its line, stopping before a hand: see that course's [assistant guide](../1%20-%20Microbits%20-%20Blocks%20to%20Python/assistant_guide.md#the-whats-next-demo)). Try each week's Start here, and note what was easy, what was fiddly and how long it took (that's what turns the sketch into lessons):
1. **Make it move:** add the extension in MakeCode, drive forward 1 second, then try a square. How square is it? (No encoders: moves are by time.)
2. **Don't crash:** stop before a wall with the ultrasonic sensor. How far does it see, and does it see a chair leg or a cushion?
3. **Follow the road:** a loop of black tape on lining paper, then a marker line. Which works, how thick, and does it need calibrating?
4. **Light and sound:** shine a torch at the light sensors (which side reads brighter?), and clap at the microphone with the motors running: does it hear a clap over the motors?
5. **Remotes:** the infrared remote in MakeCode, then in Python with Python Hackers' `ir.py` on pin 16; then a tilt remote by radio.
6. **Mission:** a small road map with a junction and a box in the road. Can it drive itself, and stop?
7. **Debugging:** a radio bridge (the robot sends its line and distance readings, a second micro:bit on the laptop prints them), and the wheels-up `print`.
8. **Python:** do the same moves in MakeCode's Python tab, then in MicroPython on python.microbit.org. Which one is good enough for a course?
9. **Batteries:** how long does a set last driving around?

### Ruled out for the club: a robot per team, cameras and grippers (21 December 2026)
Our first pick (14 December 2026) was a robot for every team, each with an AI camera and a gripper: **about £850** for 6 DFRobot Maqueen Plus V3 robots, 6 grippers and 4 HuskyLens cameras. **Decided 21 December 2026:** too much, and Kuro already has a robot that does most of the course. So Keyestudios (3 for Python Hackers, two pairs to each), and no cameras (which also takes away the worry about cameras and students' faces).

| Robot or add-on | Each | Why not |
|---|---|---|
| [DFRobot Maqueen Plus V3](https://thepihut.com/products/maqueen-plus-v3-advanced-matrix-laser-navigation-stem-robot-for-competitions-aa-battery) (The Pi Hut, AA) | £69.60 | 2½ times the Keyestudio. It has encoders (exact moves), 5 line sensors and a laser distance sensor, but its servo and gripper support wasn't documented |
| [DFRobot HuskyLens AI camera](https://uk.rs-online.com/web/p/stem-electronic-components/2049898) (RS) | about £55 | No cameras (decided 21 December 2026). The Keyestudio has no socket for one anyway |
| [Maqueen Mechanic Beetle gripper](https://thepihut.com/products/micro-maqueen-mechanic-beetle) (The Pi Hut) | about £15.50 | No grippers: the Keyestudio has no servo ports |
| [Elecfreaks Smart Cutebot Pro](https://thepihut.com/products/smart-cutebot-pro-for-micro-bit) (The Pi Hut) | £67.10 | The old fallback: servo ports and a camera mount, but an 18650 battery, and we don't need them now |
| [DFRobot Maqueen Plus V2](https://thepihut.com/products/micro-maqueen-plus-v2-aa-battery-advanced-stem-education-robot-for-micro-bit) | was about £48 | Discontinued (The Pi Hut, 14 December 2026) |
| [Kitronik :MOVE Motor](https://www.kitronik.co.uk/5683) | £35.70 | Fine, but a different robot from Kuro's, so his demos and our driver wouldn't run on it |

### Ruled out: drones (21 December 2026)
**Decided 21 December 2026: robots only, no drones.** Kept for a possible later course. A drone costs **about 8 times a Keyestudio robot** (£239 against £28), and a crash costs propellers, batteries and sometimes a motor. **No drone on sale in the UK now has a camera students' code can use** (checked 14 December 2026).

| Drone | Each | Coded with | Senses | Notes |
|---|---|---|---|---|
| **[Robolink CoDrone EDU](https://creative-hut.com/products/robolink-codrone-edu)** (**our pick, if drones**) | £238.80 (Creative Hut, in stock) | Python or Blockly on a laptop, through its controller | Range sensors at the front and underneath, a colour sensor underneath, lights. **No camera** | Made for classrooms, still made, spares in stock. Python and its library installed on the laptops beforehand. To check: its propeller guards and weight. |
| [Robolink CoDrone EDU Plus](https://www.robolink.com/pages/codrone-edu-plus) | no price yet | Python or Blockly | **Front and downward cameras code can use** (markers, colours, machine learning), plus the EDU's sensors | Announced June 2026, shipping "during the 2026-27 school year", for students who've flown before. No UK seller yet. **The one to wait for** if we want drones that see. |
| LiteBee Wing (no product link found) | £227.99 (Scan, pre-order, no date) | Scratch or Python | An 8 MP camera, propeller guards | Can code use the camera? Not confirmed, and a US seller lists it as closing out. |
| [MakeKit Air:bit 2](https://uk.robotshop.com/products/airbit-2-programmable-drone-kit-w-2x-microbit) | £106 without micro:bits (RobotShop) | A micro:bit in MakeCode, flown with a second micro:bit | No distance sensors; its optional camera only sends video to a phone: **code can't see** | The best fit with micro:bits (same editor, same radio), and students build it (check: no soldering). Spares: a Fly More kit (£31.48, RobotShop UK). |
| [Ryze Tello EDU](https://www.dronesdirect.co.uk/p/telloedu/dji-tello-edu-drone) | about £138 to £155 (leftover stock) | Python on a laptop, over the drone's WiFi | A camera Python can use, a downward laser, mission pads | **Discontinued:** DJI stopped selling the Tello and its education range in January 2024. Its propellers are already "no longer available" at UK shops, and batteries are scarce ([Creative Hut](https://creative-hut.com/products/tello-drone-flight-battery), £17.68). Out. |

## Sources
- DFRobot's wiki for the [Maqueen Plus V3 (AA)](https://wiki.dfrobot.com/SKU_MBT0050_Maqueen_Plus_V3) and its [getting started](https://wiki.dfrobot.com/mbt0050-aa/docs/23834) page
- DFRobot forum: [MicroPython support for Maqueen Plus V2/V3 motor encoders](https://www.dfrobot.com/forum/topic/401092); the community library [dfrobot-maqueenplus-python](https://github.com/thomasduvinage/dfrobot-maqueenplus-python)
- Line sensors and markers: [Microsoft MicroCode's robot line follow](https://microsoft.github.io/microcode/docs/samples/robot-follow-line) and [SparkFun's micro:bot line following guide](https://learn.sparkfun.com/tutorials/microbot-kit-experiment-guide/experiment-3-following-a-line)
- An overview of what's on sale: Little Bird's [teacher's guide to micro:bit robots](https://littlebirdelectronics.com.au/guides/teachers-guide-to-microbit-robots)
