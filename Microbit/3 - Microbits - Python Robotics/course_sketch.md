# micro:bits: Python Robotics: a course sketch
A first sketch of a 6-week intro to robotics, built around the robot we have: the **Keyestudio Smart Robot Car (KS4036F)**, 2 for the club plus Kuro's own (decided 21 December 2026; no cameras, no drones). Not a course yet: no handouts or short links until it's agreed and funded. Back to the [README](README.md) · The open questions are in [PLAN.md](../../PLAN.md#microbit-3-python-robotics).

## The big idea
Every robot, from a toy buggy to a self-driving car or a Mars rover, does the same three things, over and over:
1. **Sense:** what's around me? (Distance, lines on the floor, light, sound.)
2. **Think:** what should I do about it? (The code: `if`, modes, maths.)
3. **Act:** move, turn, light up, beep.

![Three boxes in a loop: Sense (what's around me? a wall, 8 cm ahead), Think (what should I do? closer than 10 cm?), Act (do it: turn left), then a dashed arrow back to Sense: sense again, many times a second](ideas/sense_think_act.png)

Each week adds one new way to sense or act, and one new way to think. Students already know the thinking from Blocks to Python and Python Hackers (functions, `if`, loops, modes, debugging, test tables): now it moves.

## How it would run
- **Teams of 3, two teams to a robot:** 4 teams share the club's 2 robots, and Kuro's own robot is the teacher's demo and the spare ([how 2 robots work](BOM.md#how-2-robots-work-for-a-class-of-12)). Each team codes its own micro:bit and swaps it into the robot for its turn (robot switched off). In a team, one codes, one runs the robot, one keeps the test table, swapping each step.
- **Short turns:** one test, then back to the laptop, so the other team gets the robot while you fix your code. Steps that don't need the robot fill the wait: planning, drawing the map, the test table, the remote micro:bit.
- **The same class shape as the other micro:bit courses:** a Start here step in the first 5 minutes (the robot does *something*), then **Today**'s 3 to 5 steps (each a line on the handout, linking to its own tutorial page), then **More** for teams who finish. Fast teams never run out.
- **A floor area per robot,** taped out (our classroom has room), so robots don't crash into each other. **Teams draw their own maps** on big paper (roads in black tape, buildings and signs in pen): cheaper than printed mats, and much more fun. Plus one shared big map for missions.
- **Debugging is physical now:** "is it the code, the robot, or the floor?" A robot that turns 85° instead of 90° isn't a bug in your code: it's the real world. Measuring and adjusting (calibrating) is part of every week.
- **Test tables** from Python Hackers carry on: write down what the robot should do, run every row after every change.
- **Kuro's demos** are the starting points: [demos/](demos/README.md) has a driver and working programs for this robot, written 21 December 2026.

## Two ways to run it
**A. Structured:** the six weeks below, one handout a week, like the other micro:bit courses. Everyone does the same Start here step, then Today's steps at their own speed, and More if they finish.

**B. Gatchaman teams:** the [Science Ninja Team Gatchaman](../../Other%20Courses/Science%20Ninja%20Team%20Gatchaman/CONCEPT.md) way. Robots suit it well: they're naturally a team thing, open-ended, and full of "how do we make it do *that*?" problems.
- **Weeks 1 and 2 together:** everyone does *Make it move* and *Don't crash*, so every team knows how to drive and sense.
- **Weeks 3 to 6, two project teams of 6** (one robot each, with Kuro's as the spare): each team picks (or invents) a project from the ideas bank below: a self-driving car on a road map, a robot pet, a guard dog, a maze solver. The other weeks' pages become **reference pages** teams dip into when they need line following, light sensing or the remote, not lessons everyone follows.
- **Each team has two adults** (as always): an experienced developer as facilitator (plans, asks questions, helps them work out how to find out, doesn't drive) and a younger assistant (great experience for them, and someone closer to the students' age).
- **Every week starts with a 5-minute stand-up:** what did we do, what's next, what's stuck? It ends by writing down next week's goal. Teams keep a test table and a project notebook (paper is fine).
- **Week 6:** each team runs its robot on the big map, and shows their families at pickup (not show and tell to the class).
- **The catch:** it needs more adults who are comfortable letting students lead, and 6 is a big team: give everyone a job (coder, tester, map-maker, recorder) and swap.

A mix works too: structured for most of the class, and a Gatchaman team for the students who've raced ahead or want to build their own thing.

## The six weeks (a sketch)
| Week | Title | Sense / think / act | Start here | Main idea | Real-world link |
|---|---|---|---|---|---|
| 1 | **Make it move** | Act | Drive forward 1 second, then stop | Functions for moves (`forward(ms)`, `turn(ms)`), then a square, a dance with the headlights. Calibrating: why the square isn't square (no encoders: moves are by time) | Factory robots, delivery robots |
| 2 | **Don't crash** | Sense distance (sonar), `if` | Stop before the wall | The sense, think, act loop with the ultrasonic sensor. A robot pet that follows your hand, or runs away from it; a robot vacuum that turns away from walls | Parking sensors, robot vacuums |
| 3 | **Follow the road** | Sense lines, feedback | Follow a loop of black tape | Line following with 2 sensors, from wobbly to smoother (slower, smaller turns). Junctions and stops on the team's own road map. A tape program: strips on the floor tell it what to do | Warehouse robots, self-driving cars' lane keeping |
| 4 | **Light and sound** | Sense light, sound and touch; compare sensors | The headlights glow brighter as you shine a torch | The 2 light sensors: a moth that follows a torch, a cockroach that hides from it (which side is brighter? steer that way). The micro:bit's microphone: clap to start, stop when it's loud. Its accelerometer: "don't pick me up!" Which sense is best for which job? | Mars rovers following the sun, smart speakers, phones that know they've been dropped |
| 5 | **Remotes and robot pets** | Infrared and radio; act with lights and sound; modes | Drive it with the infrared remote in the box | How remotes work: the infrared remote (the codes from Python Hackers' Week 3), then a tilt remote by radio from a second micro:bit. A robot pet with moods (modes from Python Hackers: sleepy, happy, scared), each with its own lights, sounds and moves, and a face of LEGO or card on its building-block holes. Or a guard dog that wakes when something comes close | TV remotes, robot pets, security robots |
| 6 | **Mission day** | All of it | (none: plan first) | Each team plans and runs a mission on the big map: drive the roads to a parking bay, stop for obstacles, follow a torch home. Plan, test table, one part at a time | How real robots are built and tested |

**No drones** (decided 21 December 2026): robots only. Drones were priced and compared (in the [BOM](BOM.md#ruled-out-drones-21-december-2026)), and kept for a possible later course. **No cameras** and no grippers either (21 December 2026): the [BOM](BOM.md#ruled-out-a-robot-per-team-cameras-and-grippers-21-december-2026) says why.

## Ideas bank (for challenges, more to try, and Week 6 missions)
Kuro's demos already do several of these: [demos/](demos/README.md).
- **Moving:** draw a shape with a pen taped to the robot; a dance routine to music, with the headlights; a race to the line where the *slowest* finisher wins (no button bashing, no crashing); remote control by tilting a second micro:bit (radio).
- **Sensing:** stop at the table edge (line sensors looking down); a maze with the "keep your hand on the left wall" rule (the ultrasonic sensor); count laps; a lap timer.
- **Light:** a moth and a cockroach; a robot that finds the brightest spot in the room; a robot that sleeps when the lights go off.
- **Hearing:** clap to start, clap commands (one clap go, two claps turn), stop when it's loud, a robot pet that comes when called (loudly).
- **Infrared:** drive with the remote in the box, or any TV remote; why does a remote stop working through your hand but not through a thin sheet of paper?
- **A self-driving car:** a road map with lane lines and junctions, and the robot drives itself, stopping when something's in the road (Week 3's line following plus Week 2's sonar). The best Week 6 mission.
- **Robot pets:** moods as modes (sleepy, happy, scared, hungry), sounds and lights for each, it gets bored if you ignore it, "don't pick me up!" A personality using `random`.
- **Guard dog and police car:** wakes when something comes close, barks, flashes red and blue, counts the intruders.
- **A tape program:** strips of tape on the floor are the program (1 strip beep, 2 spin, 3 dance): a robot that reads its instructions, like a barcode.
- **Robots together:** two robots talking by radio (a convoy: the second follows the first), a relay.
- **Talk about it (5 minutes, any week):** who's responsible when a self-driving car makes a mistake? Should robots look like people or animals? What jobs should robots do? What should a robot be allowed to record about the people near it?

## Safety
- **Batteries:** rechargeable AAAs, charged by Kuro at home; never use a swollen or leaking one.
- **Moving parts:** fingers away from the wheels; robots on the floor or on a mat with edges, not running off tables.
- **Swapping micro:bits:** robot switched off first, every time.

## What it reuses
- **From Blocks to Python:** radio, MicroPython on python.microbit.org (decided 21 December 2026, with our own driver for the robot), `print`/serial, logging (log a robot's journey), tests. The robot itself is Blocks to Python's Week 6 demo, so students may have seen it.
- **From Python Hackers:** the ultrasonic distance sensor (now the robot's eyes), the infrared codes (Week 3), modes, test tables, "circuit or code?" (now "code, robot, or floor?"), building one part at a time.
- **No soldering, ever:** the robot is built with screws and plugs, nothing hot.
