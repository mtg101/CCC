# Demo: stop before a hand, a robot pet. Press A to go, B to stop.
# It creeps forward, stops and says hello when your hand is close, and backs off if
# you come too close. Move your hand away slowly and it follows you.
# Needs minicar.py added to the project. From Catford Coding Club. GPL-3.0-or-later.
from microbit import *
import minicar
import music

NEAR = 10   # cm: closer than this, it backs off
STOP = 20   # cm: closer than this, it stops
SPEED = 35

BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

while True:
    display.show(Image.ARROW_N)   # waiting: press A
    while not button_a.was_pressed():
        sleep(20)
    stopped = False
    while not button_b.was_pressed():
        cm = minicar.distance()
        if cm is not None and cm < NEAR:      # too close: back off
            minicar.drive(-SPEED, -SPEED)
            minicar.lights(RED, RED)
            display.show(Image.SURPRISED)
            stopped = False
        elif cm is not None and cm < STOP:    # just right: stop and say hello
            minicar.stop()
            minicar.lights(GREEN, GREEN)
            display.show(Image.HAPPY)
            if not stopped:
                music.pitch(880, 100, wait=False)
            stopped = True
        else:                                 # nothing near: creep forward
            minicar.drive(SPEED, SPEED)
            minicar.lights(BLUE, BLUE)
            display.show(Image.ASLEEP)
            stopped = False
        sleep(60)
    minicar.stop()
    minicar.lights_off()
