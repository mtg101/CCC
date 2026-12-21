# Demo: radio remote, the remote's half. Goes on a micro:bit with a battery pack, not
# on the robot (radio_robot.py goes on the robot). Tilt forward, back, left or right to
# drive; hold it flat to stop. No robot.py needed. From Catford Coding Club. GPL-3.0-or-later.
from microbit import *
import radio

GROUP = 42    # the same number as the robot's
TILT = 300    # how far to tilt before it moves

radio.config(group=GROUP)
radio.on()

while True:
    x = accelerometer.get_x()   # tilt left (-) and right (+)
    y = accelerometer.get_y()   # tilt forward (-) and back (+)
    if y < -TILT:
        move, arrow = "F", Image.ARROW_N
    elif y > TILT:
        move, arrow = "B", Image.ARROW_S
    elif x < -TILT:
        move, arrow = "L", Image.ARROW_W
    elif x > TILT:
        move, arrow = "R", Image.ARROW_E
    else:
        move, arrow = "S", Image.SQUARE_SMALL
    radio.send(move)
    display.show(arrow)
    sleep(100)
