# micro:bits: Python Robotics: a course sketch
A first sketch of a 6-week intro to robotics, written so it works with **whichever robots (or drones) we end up buying**. Not a course yet: no handouts or short links until we've picked the kit and tried it. Back to the [README](README.md) · The open questions are in [PLAN.md](../../PLAN.md#microbit-3-python-robotics).

## The big idea
Every robot, from a toy buggy to a self-driving car or a Mars rover, does the same three things, over and over:
1. **Sense:** what's around me? (Distance, lines on the floor, light, sound, a camera.)
2. **Think:** what should I do about it? (The code: `if`, modes, maths.)
3. **Act:** move, turn, grab, light up, beep.

![Three boxes in a loop: Sense (what's around me? a wall, 8 cm ahead), Think (what should I do? closer than 10 cm?), Act (do it: turn left), then a dashed arrow back to Sense: sense again, many times a second](ideas/sense_think_act.png)

Each week adds one new way to sense or act, and one new way to think. Students already know the thinking from Blocks to Python and Python Hackers (functions, `if`, loops, modes, debugging, test tables): now it moves.

## How it would run
- **Teams of 2, 3 or 4 per robot**, not one each: robots cost too much, and robots are better in teams anyway (one drives the code, one watches the robot, one keeps the test table). Swap jobs each step. What each team size costs: [BOM.md](BOM.md#at-a-glance-what-it-costs). The cheapest way is one robot for the whole class: teams code their own micro:bit and plug it into the robot for their turn ([how it works](BOM.md#the-cheapest-one-robot-for-the-whole-class)).
- **The same class shape as the other micro:bit courses:** a Start here step in the first 5 minutes (the robot does *something*), then **Today**'s 3 to 5 steps (each a line on the handout, linking to its own tutorial page), then **More** for teams who finish. Fast teams never run out.
- **A floor area per team,** taped out, so robots don't crash into each other. **Teams draw their own maps** on big paper (roads in black tape, buildings and signs in pen): cheaper than printed mats, and much more fun. Plus one shared big map for missions.
- **Debugging is physical now:** "is it the code, the robot, or the floor?" A robot that turns 85° instead of 90° isn't a bug in your code: it's the real world. Measuring and adjusting (calibrating) is part of every week.
- **Test tables** from Python Hackers carry on: write down what the robot should do, run every row after every change.

## Two ways to run it
**A. Structured:** the six weeks below, one handout a week, like the other micro:bit courses. Everyone does the same Start here step, then Today's steps at their own speed, and More if they finish.

**B. Gatchaman teams:** the [Science Ninja Team Gatchaman](../../Other%20Courses/Science%20Ninja%20Team%20Gatchaman/CONCEPT.md) way. Robots suit it well: they're naturally a team thing, open-ended, and full of "how do we make it do *that*?" problems.
- **Weeks 1 and 2 together:** everyone does *Make it move* and *Don't crash*, so every team knows how to drive and sense.
- **Weeks 3 to 6, in teams of 3 or 4** (one robot each): each team picks (or invents) a project from the ideas bank below: an AI-driven car, a robot pet, a lock box, a maze solver, a robot football team. The other weeks' pages become **reference pages** teams dip into when they need line following, the camera or a gripper, not lessons everyone follows.
- **Each team has two adults** (as always): an experienced developer as facilitator (plans, asks questions, helps them work out how to find out, doesn't drive) and a younger assistant (great experience for them, and someone closer to the students' age).
- **Every week starts with a 5-minute stand-up:** what did we do, what's next, what's stuck? It ends by writing down next week's goal. Teams keep a test table and a project notebook (paper is fine).
- **Week 6:** each team runs its robot on the big map, and shows their families at pickup (not show and tell to the class).
- **The catch:** it needs more adults who are comfortable letting students lead, and enough robots and parts for very different projects. Maybe a small budget per team, as in the concept notes.

A mix works too: structured for most of the class, and a Gatchaman team for the students who've raced ahead or want to build their own thing.

## The six weeks (a sketch)
| Week | Title | Sense / think / act | Start here | Main idea | Real-world link |
|---|---|---|---|---|---|
| 1 | **Make it move** | Act | Drive forward 1 second, then stop | Functions for moves (`forward(cm)`, `turn(degrees)`), then a square, a dance. Calibrating: why the square isn't square | Factory robots, delivery robots |
| 2 | **Don't crash** | Sense distance, `if` | Stop before the wall | The sense, think, act loop. A robot pet that follows your hand, or runs away from it. Bumpers | Parking sensors, robot vacuums |
| 3 | **Follow the road** | Sense lines, feedback | Follow a straight black line | Line following, from wobbly (left/right) to smooth (turn more the further off you are). Junctions on the team's own road map | Warehouse robots, self-driving cars' lane keeping |
| 4 | **Robots that see** | Sense with an AI camera | The robot says hello when it sees a colour | What AI vision is: it learns from examples, it gives a "how sure am I", and it gets things wrong. Colours, tags, then objects. Stop at a stop sign, follow a ball | Self-driving cars, face unlock, sorting machines |
| 5 | **Robots that do things** | Act: servos, grippers, latches; modes | Open and close the gripper | A robot pet with moods (modes from Python Hackers), or a lock box that opens for the right tag or code. Pick up and deliver | Robot arms, smart locks, robot pets |
| 6 | **Mission day** | All of it | (none: plan first) | Each team plans and runs a mission on the big map: deliver a parcel along the roads, avoid obstacles, park in a bay. Plan, test table, one part at a time | How real robots are built and tested |

If we get **drones**, they follow the same six weeks in the air: take off, hover and land (move), don't hit the wall (sense), follow a route of coloured pads (follow the road), find a colour with its colour sensor (a camera, if we wait for a drone that has one), carry something very light (do things), and an obstacle course (mission day). Three ways to use them (priced in [BOM.md](BOM.md#at-a-glance-what-it-costs)):
- **Drones instead of robots:** the dearest per team, and a lot of drones in one room.
- **Half and half, swapping:** half the teams fly while half drive, and they swap every other week (or halfway). Each week's handout has a robot page and a drone page with the same idea. Fewer drones in the air at once.
- **Both at once:** each team's robot and drone work together: a coloured pad on the robot's back for the drone to find and land on, or the drone scouts the map and the team steers the robot. A great Week 6 mission, even if it's only one shared pair.

## Ideas bank (for challenges, more to try, and Week 6 missions)
- **Moving:** draw a shape with a pen taped to the robot; a dance routine to music; a race to the line where the *slowest* finisher wins (no button bashing, no crashing); remote control by tilting a second micro:bit (radio).
- **Sensing:** stop at the table edge (line sensors looking down); follow a torch; clap to start; a maze with the "keep your hand on the left wall" rule; count laps.
- **Sonar against lidar:** measure the same wall with an ultrasonic sensor (sound, like bats: borrowed from Python Hackers, as the robot only has a laser) and the robot's laser sensor (light): which is closer to the tape measure? Which sees a plastic bottle, a cushion, a chair leg? Why do self-driving cars carry both, plus cameras?
- **Hearing:** clap to start, stop when it's loud, a robot pet that comes when called (loudly), a robot that turns away from noise. Does a drone hear anything over its propellers?
- **AI camera:** follow a coloured ball; recognise picture cards (traffic signs on the team's road map: stop, turn left, go faster); learn a new object from a few examples, then test how often it's right; a robot that sorts coloured blocks.
- **An AI-driven car:** a road map with lane lines and printed signs, and the car drives itself: lane keeping (Week 3) plus signs (Week 4). The best Week 6 mission if the kit can do it.
- **Doing things:** a lock box (servo latch; opens for the right tag, card or button code; a test table for every way to try to break in); a robot arm that stacks blocks; a delivery robot with a gripper.
- **Robot pets:** moods as modes (sleepy, happy, scared, hungry), sounds and lights for each, it gets bored if you ignore it, it follows its owner's tag. A personality using `random`.
- **Robots together:** two robots talking by radio (a convoy: the second follows the first), robot football with a light ball, a relay.
- **Talk about it (5 minutes, any week):** who's responsible when a self-driving car makes a mistake? Should robots look like people or animals? What jobs should robots do? What should a camera be allowed to remember?

## Safety and safeguarding (to check before anything's bought)
- **Cameras and faces:** students mustn't be photographed, recorded or have their faces stored. Faces would be practised on **printed pictures** (cartoon or stock faces), never students, unless the Club Manager says otherwise. Check whether a camera stores anything, and where. Ask the Club Manager before any "recognise a face" lesson.
- **Drones (if any):** small, light, indoor-only ones with **propeller guards**; one flying at a time per area, in a marked zone, with an assistant; hair tied back; nobody under it. Check the UK rules for flying indoors and anything else that applies.
- **Batteries:** rechargeable (especially LiPo) batteries need careful charging and storing: follow the maker's rules, charge only when a grown-up is there, and never use a swollen one.
- **Moving parts:** fingers away from wheels and grippers; robots on the floor or on a mat with edges, not running off tables.

## What it reuses
- **From Blocks to Python:** radio, MicroPython or MakeCode Python, the debugger, `print`/serial, logging (log a robot's journey), tests.
- **From Python Hackers:** the distance sensor (now the robot's eyes), modes, test tables, "circuit or code?" (now "code, robot, or floor?"), building one part at a time.
- **No soldering, ever:** every robot, sensor and camera must plug or clip together. Kits that need soldering are out.
