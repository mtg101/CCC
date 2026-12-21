# micro:bits: Python Robotics
![Under construction](../under_construction.svg)

> **A sketch, not a course yet.** There's a [course sketch](course_sketch.md) that works with whichever robots (or drones) we pick. Handouts wait until we've chosen and tried the kit, and that waits on the cost and the open questions in [PLAN.md](../../PLAN.md#microbit-3-python-robotics).

Robots, steered by a **BBC micro:bit** (BBC as in the British Broadcasting Corporation: [why](../README.md#why-bbc)), that move, sense the world and react: drive around maps they've drawn themselves, follow roads, stop before walls, see colours, signs and objects with an AI camera, and do things (grab, unlock, act like a pet). Maybe drones too. Very cool, and the most "wow" of any micro:bit course. The catch is the kit.

## Who it's for, and where it fits
**Ages:** 10+. The third micro:bit course, coded in Python: after [micro:bits: Blocks to Python](../1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md), and ideally [micro:bits: Python Hackers](../2%20-%20Microbits%20-%20Python%20Hackers/README.md), whose students will know distance sensing already (with sound): the robot measures with a laser. Anyone stuck can flip to Blocks in MakeCode.

## Kit
A robot buggy that the micro:bit plugs into, with line-following and distance sensors. No printed mats: teams draw their own maps (roads, mazes, a city) on big paper, with black tape for the lines. Every team's robot gets an AI camera that recognises colours, tags or objects.

- **Senses, all of them:** every team's robot gets an AI camera (seeing), a laser distance sensor (lidar, built into the robot), line sensors, and the micro:bit's own microphone (hearing), accelerometer and compass. See [The senses we cover](BOM.md#the-senses-we-cover).
- **Our first pick (14 December 2026): robots only, in teams of 3, about £850.** 6 DFRobot Maqueen Plus V3 robots (4 teams, a spare and a demo; V3 is the robot's version, and each carries one of our micro:bit V2s), £69.60 each, with a laser distance sensor built in and made by the HuskyLens camera's maker, each with a gripper, plus a HuskyLens AI camera (about £55) per team, and rechargeable batteries. (The V2 we'd picked first is discontinued.) Teams of 2 would be about £1,150, and teams of 4 about £710 (see [Our pick](BOM.md#our-pick-a-first-guess-14-december-2026)). Not one per student. **The cheapest:** one robot for the whole class, teams taking turns with their own micro:bits, about £210 ([how it works](BOM.md#the-cheapest-one-robot-for-the-whole-class)).
- **Drones (an option, not in the first pick):** about twice a robot with its camera and gripper (£270 against £140). The Tello EDU, whose camera Python could use, is discontinued, and no drone on sale now has a camera students' code can use. If we have drones, the pick is the Robolink CoDrone EDU (range and colour sensors, Python): half and half with teams swapping is about £1,660 in teams of 3. Its maker's CoDrone EDU Plus, with cameras, is due in 2027. All priced in the [BOM](BOM.md#at-a-glance-what-it-costs).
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
New to micro:bit robots? Start with [the basics](robot_basics.md): how they move, follow a line drawn on the floor, sense, and get coded, and what to try on a first robot. Kuro's own robot to learn on, a Keyestudio car: [his guide to it](keyestudio_car.md) and [its demos](demos/README.md). Which robots, which camera, whether drones, funding and safety are all open questions, listed in [PLAN.md](../../PLAN.md#microbit-3-python-robotics).

## Why it fits us
Very visible, physical feedback, and group work for free (one robot per small team). It could run as weekly handouts, or as [Science Ninja Team Gatchaman](../../Other%20Courses/Science%20Ninja%20Team%20Gatchaman/CONCEPT.md) project teams, each with a facilitator and a younger assistant (see [Two ways to run it](course_sketch.md#two-ways-to-run-it)).
