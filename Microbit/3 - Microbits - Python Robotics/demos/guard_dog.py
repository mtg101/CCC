# Demo: guard dog. Press A to put it on guard (it gives you 3 seconds to step away),
# then it sits watching. Anything closer than 30 cm sets it off: red flashing lights,
# a siren, a "who's there?" face, and a little lunge. It counts the intruders.
# B stops it and shows the count.
# Needs robot.py added to the project. From Catford Coding Club. GPL-3.0-or-later.
from microbit import *
import robot
import music

ALARM_CM = 30    # closer than this is an intruder
CLEAR_MS = 2000  # nothing there for this long: back to watching

RED = (255, 0, 0)
BLUE = (0, 0, 255)
DIM_GREEN = (0, 40, 0)
OFF = (0, 0, 0)


def close():
    cm = robot.distance()
    return cm is not None and cm < ALARM_CM


def alarm():
    # Lunge forward and back, then flash and wail until it's been clear a while.
    display.show(Image.SURPRISED)
    robot.drive(60, 60)
    sleep(150)
    robot.drive(-60, -60)
    sleep(150)
    robot.stop()
    clear_since = running_time()
    flash = False
    while running_time() - clear_since < CLEAR_MS:
        if close():
            clear_since = running_time()
        flash = not flash
        if flash:
            robot.lights(RED, BLUE)
            music.pitch(900, 150, wait=False)
            display.show("?")
        else:
            robot.lights(BLUE, RED)
            music.pitch(600, 150, wait=False)
            display.show(Image.ANGRY)
        sleep(200)
        if button_b.is_pressed():
            return


while True:
    display.show(Image.ARROW_N)   # waiting: press A
    while not button_a.was_pressed():
        sleep(20)
    for count in "321":           # time to step away
        display.show(count)
        sleep(1000)
    intruders = 0
    while not button_b.was_pressed():
        if close():
            intruders += 1
            alarm()
        robot.lights(DIM_GREEN, DIM_GREEN)
        display.show(Image.ASLEEP)
        sleep(100)
    robot.stop()
    robot.lights_off()
    display.scroll("Intruders: " + str(intruders))
