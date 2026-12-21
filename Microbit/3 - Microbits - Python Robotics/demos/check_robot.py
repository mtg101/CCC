# Check the robot: run this first, with the robot on a box, its wheels in the air.
# It checks the driver (robot.py) drives the right wheel, the right way, with the
# right colours, then shows what the sensors see. Press A to go to the next step.
#   1. L: the LEFT wheel turns FORWARDS for 2 seconds
#   2. R: the RIGHT wheel turns FORWARDS for 2 seconds
#   3. B: both wheels turn BACKWARDS for 2 seconds
#   4. the LEFT headlight red, green, blue, then the RIGHT one red, green, blue
#   5. the sensors, live: top-left and top-right lights on when that line sensor sees
#      black; the bars below grow as something comes closer (up to 50 cm away).
#      With the USB lead in, python.microbit.org's serial shows the numbers too.
# Anything wrong (the other wheel, the wrong way, the wrong colour)? Tell Claude
# which, and robot.py gets fixed.
# Needs robot.py added to the project. From Catford Coding Club. GPL-3.0-or-later.
from microbit import *
import robot

OFF = (0, 0, 0)


def step(name):
    display.show(name)
    while not button_a.was_pressed():
        sleep(20)


step("L")
robot.drive(50, 0)
sleep(2000)
robot.stop()

step("R")
robot.drive(0, 50)
sleep(2000)
robot.stop()

step("B")
robot.drive(-50, -50)
sleep(2000)
robot.stop()

step("4")
for colour in ((255, 0, 0), (0, 255, 0), (0, 0, 255)):
    robot.lights(colour, OFF)
    sleep(1000)
for colour in ((255, 0, 0), (0, 255, 0), (0, 0, 255)):
    robot.lights(OFF, colour)
    sleep(1000)
robot.lights_off()

step("5")
while True:
    left, right = robot.on_line()
    cm = robot.distance()
    light_left, light_right = robot.light()
    print("line", left, right, "cm", cm, "light", light_left, light_right)
    display.clear()
    display.set_pixel(0, 0, 9 if left else 0)
    display.set_pixel(4, 0, 9 if right else 0)
    if cm is not None and cm < 50:
        rows = 4 - cm // 13          # 1 to 4 rows: more rows, closer
        for y in range(5 - rows, 5):
            for x in range(5):
                display.set_pixel(x, y, 5)
    sleep(200)
