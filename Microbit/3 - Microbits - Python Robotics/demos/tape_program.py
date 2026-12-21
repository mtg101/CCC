# Demo: tape program. A program written on the floor in tape, that the robot reads as
# it drives over it: no laptop.
#
# Lay a strip of white paper (lining paper) on the floor, about 2 m long. Across it,
# stick groups of short black tape strips (each about 15 cm long, the paper's width),
# like a barcode. Inside a group, leave about 3 cm between strips; between groups,
# at least 20 cm. Each group is one instruction:
#   1 strip:  beep and smile
#   2 strips: spin right round, then carry on
#   3 strips: a little dance
#   4 strips: the end: stop
# Put the robot at the start of the paper, facing along it, and press A. B stops it.
# Change the tape, change the program.
#
# Needs robot.py added to the project. From Catford Coding Club. GPL-3.0-or-later.
from microbit import *
import robot
import music

SPEED = 30          # slow reads best: every strip must pass under the sensors
GAP_MS = 700        # this long on white after a strip means the group's finished
GIVE_UP_MS = 8000   # this long with no strips at all: off the end of the paper, stop
SPIN_MS = 1600      # how long a full spin takes: tune it until it's one turn

WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
PURPLE = (255, 0, 255)


def on_tape():
    left, right = robot.on_line()
    return left or right   # either sensor: the robot may cross a strip a bit skew


def do(strips):
    # Carry out one instruction: the number of strips in the group.
    robot.stop()
    display.show(strips)
    sleep(500)
    if strips == 1:                      # beep and smile
        display.show(Image.HAPPY)
        robot.lights(GREEN, GREEN)
        music.play(["C5:2", "G5:2"])
    elif strips == 2:                    # spin right round
        display.show(Image.ARROW_E)
        robot.lights(PURPLE, PURPLE)
        robot.drive(50, -50)
        sleep(SPIN_MS)
        robot.stop()
    elif strips == 3:                    # a little dance
        display.show(Image.MUSIC_QUAVERS)
        for i in range(4):
            robot.drive(-50, 50)
            robot.lights(PURPLE, WHITE)
            music.pitch(600, 150)
            robot.drive(50, -50)
            robot.lights(WHITE, PURPLE)
            music.pitch(800, 150)
        robot.stop()
    else:                                # 4 or more: the end
        return False
    robot.lights(WHITE, WHITE)
    return True


while True:
    display.show(Image.ARROW_N)   # waiting: press A
    while not button_a.was_pressed():
        sleep(20)
    display.show(Image.SQUARE_SMALL)
    robot.lights(WHITE, WHITE)
    robot.drive(SPEED, SPEED)
    strips = 0
    was_on_tape = False
    last_tape = running_time()
    running = True
    while running and not button_b.was_pressed():
        now = running_time()
        tape = on_tape()
        if tape and not was_on_tape:      # a new strip starts
            strips += 1
            music.pitch(1200, 20, wait=False)
            display.show(min(strips, 9))
        if tape:
            last_tape = now
        was_on_tape = tape
        if strips > 0 and now - last_tape > GAP_MS:   # the group's finished
            running = do(strips)
            strips = 0
            robot.drive(SPEED, SPEED)
            last_tape = running_time()
        elif strips == 0 and now - last_tape > GIVE_UP_MS:   # off the end
            running = False
        sleep(5)
    robot.stop()
    robot.lights_off()
    display.show(Image.YES)
    sleep(1000)
