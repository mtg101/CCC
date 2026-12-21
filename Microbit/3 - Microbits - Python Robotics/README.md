# micro:bits: Python Robotics
![Under construction](../under_construction.svg)

> **A sketch, not a course yet.** There's a [course sketch](course_sketch.md), built around the robot we have. Handouts wait until it's agreed and funded: the open questions are in [PLAN.md](../../PLAN.md#microbit-3-python-robotics).

Robots, steered by a **BBC micro:bit** (BBC as in the British Broadcasting Corporation: [why](../README.md#why-bbc)), that move, sense the world and react: drive around maps they've drawn themselves, follow roads, stop before walls, chase a torch, come when you clap, and turn into robot pets and guard dogs. Very cool, and the most "wow" of any micro:bit course.

## Who it's for, and where it fits
**Ages:** 10+. The third micro:bit course, coded in Python: after [micro:bits: Blocks to Python](../1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md) (whose Week 6 demo is this robot), and ideally [micro:bits: Python Hackers](../2%20-%20Microbits%20-%20Python%20Hackers/README.md), whose students already know distance sensing and infrared codes. Anyone stuck can flip to Blocks in MakeCode.

## Kit
**Decided 21 December 2026:** the robot Kuro already has, the **Keyestudio Smart Robot Car (KS4036F)** (£27.99), and the club buys **2** for the class: 4 teams of 3, two teams to a robot, each team swapping its own micro:bit in for its turn. Kuro's own robot is the teacher's demo and the spare. **About £125** with batteries, a charger and the map stationery.
- **Senses, all built in:** sonar (ultrasonic), 2 line sensors, 2 light sensors and an infrared receiver with its remote on the robot; hearing, feeling and direction on the micro:bit. Coloured headlights and the micro:bit's screen and speaker to show what it's thinking. **No cameras and no grippers.** See [The senses we cover](BOM.md#the-senses-we-cover).
- **Maps:** no printed mats: teams draw their own (roads, mazes, a city) on big paper, with black tape for the lines.
- **Also decided 21 December 2026:** robots only (no drones), micro:bit robots (not Pico ones), and MicroPython on python.microbit.org, with our own driver for the robot. The pricier first pick (a robot per team with a camera and gripper, about £850) is [ruled out](BOM.md#ruled-out-a-robot-per-team-cameras-and-grippers-21-december-2026).
- **The lists (drafts):** [KIT.md](KIT.md) (what's needed, and what for) and [BOM.md](BOM.md) (what it costs).

## The six weeks (sketch)
1. **Make it move:** functions for moves, a square, a dance, and calibrating.
2. **Don't crash:** sense, think, act with sonar; a robot pet that follows your hand.
3. **Follow the road:** line following, junctions, and a tape program read from the floor.
4. **Light and sound:** follow a torch (or hide from it), clap to start, "don't pick me up!"
5. **Remotes and robot pets:** infrared and radio remotes, a robot pet with moods, a guard dog.
6. **Mission day:** each team's mission on the big map.

The details, the ideas bank and safety: [course_sketch.md](course_sketch.md).

## Before planning
New to micro:bit robots? Start with [the basics](robot_basics.md): how they move, follow a line drawn on the floor, sense, and get coded. Then the robot itself: [Kuro's guide to it](keyestudio_robot.md) and [its demos](demos/README.md), which are the starting points for the lessons.

## Why it fits us
Very visible, physical feedback, and group work for free (a robot per two small teams). It could run as weekly handouts, or as [Science Ninja Team Gatchaman](../../Other%20Courses/Science%20Ninja%20Team%20Gatchaman/CONCEPT.md) project teams, each with a facilitator and a younger assistant (see [Two ways to run it](course_sketch.md#two-ways-to-run-it)).
