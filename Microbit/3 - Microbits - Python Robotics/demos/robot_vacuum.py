# Demo: robot vacuum. Make a room: a loop of black tape on the floor (a rectangle
# about 1 m by 1.5 m), with a few boxes inside for furniture. Put the robot inside and
# press A. It wanders about "cleaning", turns away from furniture and walls, and backs
# off the tape border, so it never escapes. B stops it.
# Needs robot.py added to the project. From Catford Coding Club. GPL-3.0-or-later.
from microbit import *
import robot
import random

SPEED = 35       # its cleaning speed
WALL_CM = 15     # closer than this to something in front: turn away
BACK_MS = 400    # how long it backs off the border
TURN_MIN = 300   # a turn lasts between these (ms): random, so it covers the room
TURN_MAX = 900

BLUE = (0, 0, 255)
AMBER = (255, 120, 0)
RED = (255, 0, 0)


def turn_random():
    # Spin left or right, for a random time, so it heads off somewhere new.
    if random.randint(0, 1) == 0:
        robot.drive(-SPEED, SPEED)
    else:
        robot.drive(SPEED, -SPEED)
    sleep(random.randint(TURN_MIN, TURN_MAX))


while True:
    display.show(Image.ARROW_N)   # waiting: press A
    while not button_a.was_pressed():
        sleep(20)
    bumps = 0
    while not button_b.was_pressed():
        left, right = robot.on_line()
        cm = robot.distance()
        if left or right:                         # the border: back off, turn
            robot.lights(RED, RED)
            display.show(Image.NO)
            robot.drive(-SPEED, -SPEED)
            sleep(BACK_MS)
            turn_random()
            bumps += 1
        elif cm is not None and cm < WALL_CM:     # furniture ahead: turn away
            robot.lights(AMBER, AMBER)
            display.show(Image.CONFUSED)
            turn_random()
            bumps += 1
        else:                                     # all clear: clean
            robot.drive(SPEED, SPEED)
            robot.lights(BLUE, BLUE)
            display.show(Image.HAPPY)
        sleep(20)
    robot.stop()
    robot.lights_off()
    display.scroll("Bumps: " + str(bumps))
