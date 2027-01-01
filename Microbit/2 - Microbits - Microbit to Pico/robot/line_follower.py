# Demo: line follower. Put the robot on a black tape road, press A to go, B to stop, or OK on the
# remote for both (handy when it's driven off).
# Needs robot.py and ir.py added to the project. From Catford Coding Club. GPL-3.0-or-later.
from microbit import *
import robot
import ir

ir.RECEIVER = pin16   # the robot's remote receiver is on pin 16
OK = 2                # the remote's OK button, as ir.py numbers it

SPEED = 35   # slow follows best: try faster once it works
TURN = 30    # how hard it turns back towards the line

GREEN = (0, 255, 0)
AMBER = (255, 120, 0)
OFF = (0, 0, 0)


def ok_pressed(wait):
    # Listens for the remote for up to `wait` milliseconds: True if OK was pressed.
    code = ir.receive(wait)
    return code is not None and ir.button(code) == OK


while True:
    display.show(Image.ARROW_N)   # waiting: press A, or OK on the remote
    while not (button_a.was_pressed() or ok_pressed(20)):
        pass
    display.show(Image.HAPPY)
    lost = 0
    while not (button_b.was_pressed() or ok_pressed(10)):   # listens for OK instead of a sleep
        left, right = robot.on_line()
        if left and right:              # on the line: straight on
            robot.drive(SPEED, SPEED)
            robot.lights(GREEN, GREEN)
            lost = 0
        elif left:                      # the line's to the left: turn left
            robot.drive(-TURN, SPEED)
            robot.lights(AMBER, OFF)
            lost = 0
        elif right:                     # the line's to the right: turn right
            robot.drive(SPEED, -TURN)
            robot.lights(OFF, AMBER)
            lost = 0
        else:                           # lost it: keep going a moment, then stop
            lost += 1
            if lost > 25:
                robot.stop()
                robot.lights((255, 0, 0), (255, 0, 0))
                display.show(Image.CONFUSED)
    robot.stop()
    robot.lights_off()
