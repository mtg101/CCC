# Demo: line follower. Put the car on a black tape road, press A to go, B to stop.
# Needs minicar.py added to the project. From Catford Coding Club. GPL-3.0-or-later.
from microbit import *
import minicar

SPEED = 35   # slow follows best: try faster once it works
TURN = 30    # how hard it turns back towards the line

GREEN = (0, 255, 0)
AMBER = (255, 120, 0)
OFF = (0, 0, 0)

while True:
    display.show(Image.ARROW_N)   # waiting: press A
    while not button_a.was_pressed():
        sleep(20)
    display.show(Image.HAPPY)
    lost = 0
    while not button_b.was_pressed():
        left, right = minicar.on_line()
        if left and right:              # on the line: straight on
            minicar.drive(SPEED, SPEED)
            minicar.lights(GREEN, GREEN)
            lost = 0
        elif left:                      # the line's to the left: turn left
            minicar.drive(-TURN, SPEED)
            minicar.lights(AMBER, OFF)
            lost = 0
        elif right:                     # the line's to the right: turn right
            minicar.drive(SPEED, -TURN)
            minicar.lights(OFF, AMBER)
            lost = 0
        else:                           # lost it: keep going a moment, then stop
            lost += 1
            if lost > 25:
                minicar.stop()
                minicar.lights((255, 0, 0), (255, 0, 0))
                display.show(Image.CONFUSED)
        sleep(10)
    minicar.stop()
    minicar.lights_off()
