# Demo: stop before a hand, a robot pet. Press A to go, B to stop, or OK on the remote for both
# (handy when it's driven off).
# It creeps forward, stops and says hello when your hand is close, and backs off if
# you come too close. Move your hand away slowly and it follows you.
# Needs robot.py and ir.py added to the project. From Catford Coding Club. GPL-3.0-or-later.
from microbit import *
import robot
import music
import ir

ir.RECEIVER = pin16   # the robot's remote receiver is on pin 16
OK = 2                # the remote's OK button, as ir.py numbers it

NEAR = 10   # cm: closer than this, it backs off
STOP = 20   # cm: closer than this, it stops
SPEED = 35

BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)


def ok_pressed(wait):
    # Listens for the remote for up to `wait` milliseconds: True if OK was pressed.
    code = ir.receive(wait)
    return code is not None and ir.button(code) == OK


while True:
    display.show(Image.ARROW_N)   # waiting: press A, or OK on the remote
    while not (button_a.was_pressed() or ok_pressed(20)):
        pass
    stopped = False
    while not (button_b.was_pressed() or ok_pressed(60)):   # listens for OK instead of a sleep
        cm = robot.distance()
        if cm > 0 and cm < NEAR:      # too close: back off
            robot.drive(-SPEED, -SPEED)
            robot.lights(RED, RED)
            display.show(Image.SURPRISED)
            stopped = False
        elif cm > 0 and cm < STOP:    # just right: stop and say hello
            robot.stop()
            robot.lights(GREEN, GREEN)
            display.show(Image.HAPPY)
            if not stopped:
                music.pitch(880, 100, pin=None, wait=False)
            stopped = True
        else:                                 # nothing near: creep forward
            robot.drive(SPEED, SPEED)
            robot.lights(BLUE, BLUE)
            display.show(Image.ASLEEP)
            stopped = False
    robot.stop()
    robot.lights_off()
