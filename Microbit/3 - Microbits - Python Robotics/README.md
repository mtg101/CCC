# micro:bits: Python Robotics
![Under construction](../under_construction.svg)

> **A sketch, not a course yet.** There's a [course sketch](course_sketch.md) that works with whichever robots (or drones) we pick. Handouts wait until we've chosen and tried the kit, and that waits on the cost and the open questions in [PLAN.md](../../PLAN.md#microbit-3-python-robotics).

Robots that move, sense the world and react: drive around maps they've drawn themselves, follow roads, stop before walls, see colours, signs and objects with an AI camera, and do things (grab, unlock, act like a pet). Maybe drones too. Very cool, and the most "wow" of any micro:bit course. The catch is the kit.

## Who it's for, and where it fits
**Ages:** 10+. The third micro:bit course, coded in Python: after [micro:bits: Blocks to Python](../1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md), and ideally [micro:bits: Python Hackers](../2%20-%20Microbits%20-%20Python%20Hackers/README.md), whose students will know the distance sensor already: it's the robot's eyes. Anyone stuck can flip to Blocks in MakeCode.

## Kit
A robot buggy that the micro:bit plugs into, with line-following and distance sensors. No printed mats: teams draw their own maps (roads, mazes, a city) on big paper, with black tape for the lines. Fancier ones add a small camera that recognises colours, faces or tags.

- **Senses, all of them:** every team's robot gets an AI camera (seeing), a laser distance sensor (lidar) next to its sonar, and the micro:bit's own microphone (hearing), accelerometer and compass. See [The senses we cover](BOM.md#the-senses-we-cover).
- **The cost is the problem:** 8 robots for teams of 2 (6 teams, a spare and a demo), 6 for teams of 3, or 5 for teams of 4, about £48 each (front-runner: DFRobot Maqueen Plus V2, made to take a camera), plus a gripper each, a camera (about £55) and laser sensor per team, and batteries: about £1,050 in teams of 2, £750 in threes and £620 in fours (see the [guesstimates](BOM.md#at-a-glance-what-it-costs)). Not one per student.
- **Drones (maybe):** three or four times a robot's price. The front-runner was the Tello EDU, whose camera students' Python can use, but it's been discontinued (only leftover stock), so the drone choice is open again. Drones instead of robots, half and half with teams swapping (about £1,200 in teams of 3), or a robot and a drone per team working together: all priced in the [BOM](BOM.md#at-a-glance-what-it-costs).
- **The lists (drafts):** [KIT.md](KIT.md) (what's needed, and what for) and [BOM.md](BOM.md) (what it costs, and the robot choices).
- **Batteries:** spare batteries matter. Flat buggies end a class.
- **Servos** belong here too (an arm, a gripper, a turning head). We kept them out of Python Hackers because a servo can draw enough power to make the micro:bit restart, so robots need their own battery pack powering the motors.

## The six weeks (sketch)
1. **Make it move:** functions for moves, a square, a dance, and calibrating.
2. **Don't crash:** sense, think, act; a robot pet that follows your hand.
3. **Follow the road:** line following, from wobbly to smooth.
4. **Robots that see:** an AI camera: colours, tags, signs, objects, and how AI gets things wrong.
5. **Robots that do things:** servos and grippers, a lock box, a robot pet with moods.
6. **Mission day:** each team's mission on the big map.

The details, the ideas bank (AI-driven cars, mazes, robot football, robot pets) and safety: [course_sketch.md](course_sketch.md).

## Before planning
Which robots, which camera, whether drones, funding and safety are all open questions, listed in [PLAN.md](../../PLAN.md#microbit-3-python-robotics).

## Why it fits us
Very visible, physical feedback, and group work for free (one robot per small team). It could run as weekly handouts, or as [Science Ninja Team Gatchaman](../../Other%20Courses/Science%20Ninja%20Team%20Gatchaman/CONCEPT.md) project teams, each with a facilitator and a younger assistant (see [Two ways to run it](course_sketch.md#two-ways-to-run-it)).
