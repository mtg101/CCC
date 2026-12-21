# microbit-module: robot@1.1.0
# robot.py: a driver for the Keyestudio Smart Robot Car (KS4036F), the club's robots.
# A driver is code that knows how to talk to a part, so your program doesn't have to.
# You don't need to change anything here, but you're welcome to read it.
# From Catford Coding Club's Python Hackers course. GPL-3.0-or-later.
# Written from what Keyestudio's own guide and example code say about the robot.
#
#   import robot
#   robot.drive(50, 50)              # both wheels forward at half speed (-100 to 100)
#   robot.drive(-40, 40)             # spin left on the spot
#   robot.stop()
#   robot.lights((0, 255, 0), (255, 0, 0))   # left headlight green, right red
#   robot.lights_off()
#   left, right = robot.on_line()    # True where a line sensor sees black
#   cm = robot.distance()            # how far the thing in front is, or 0 if nothing came back
#   left, right = robot.light()      # the two light sensors, 0 (dark) to 1023 (bright)
#
# In the simulator there's no robot: drive() and lights() print what the robot would do (Show serial).
#
# How the robot works: the micro:bit doesn't drive the motors or headlights itself.
# A little chip on the robot does, and the micro:bit sends it numbers over I2C
# (two wires, pins 19 and 20, shared by many parts, like the screen), at address 0x30:
#   registers 1 and 2: the left wheel (2 forwards, 1 backwards), 0 to 255
#   registers 3 and 4: the right wheel (3 forwards, 4 backwards)
#   registers 8, 7, 6: the left headlight's red, green, blue
#   registers 9, 10, 5: the right headlight's red, green, blue
# The headlights are "upside down": 0 is brightest and 255 is off. lights() turns
# that the right way up, so 255 is brightest, like everywhere else.
# The rest is on the micro:bit's own pins: the line sensors on 13 (left) and 12 (right),
# the ultrasonic distance sensor on 14 (trigger) and 15 (echo), the light sensors on 1 (left)
# and 0 (right), and the infrared receiver on 16.

from microbit import i2c, pin0, pin1, pin12, pin13, pin14, pin15
from machine import time_pulse_us
import utime

ADDRESS = 0x30
_simulator = len(i2c.scan()) > 100  # the simulator answers on every address
_said = None                         # what the simulator last printed, so it doesn't repeat itself


def _send(register, value):
    i2c.write(ADDRESS, bytes([register, value]))


def _say(words):
    global _said
    if _simulator and words != _said:
        print(words)
        _said = words


def _speed(percent):
    # -100 to 100 becomes 0 to 255, whichever way the wheel turns
    percent = max(-100, min(100, percent))
    return abs(percent) * 255 // 100


def drive(left, right):
    # Each wheel's speed, -100 (full backwards) to 100 (full forwards). 0 stops it.
    if left >= 0:
        _send(1, 0)
        _send(2, _speed(left))
    else:
        _send(2, 0)
        _send(1, _speed(left))
    if right >= 0:
        _send(4, 0)
        _send(3, _speed(right))
    else:
        _send(3, 0)
        _send(4, _speed(right))
    _say("Wheels: " + str(left) + " " + str(right))


def stop():
    drive(0, 0)


def lights(left, right):
    # Each headlight's colour as (red, green, blue), each 0 (off) to 255 (brightest).
    _send(8, 255 - left[0])
    _send(7, 255 - left[1])
    _send(6, 255 - left[2])
    _send(9, 255 - right[0])
    _send(10, 255 - right[1])
    _send(5, 255 - right[2])
    _say("Lights: " + str(left) + " " + str(right))


def lights_off():
    lights((0, 0, 0), (0, 0, 0))


pin13.set_pull(pin13.PULL_UP)
pin12.set_pull(pin12.PULL_UP)


def on_line():
    # (left, right): True where that sensor sees black. Tune the sensor's little
    # screw if it doesn't.
    return pin13.read_digital() == 1, pin12.read_digital() == 1


def distance():
    # How far the thing in front is, in cm, or 0 if nothing came back
    # (nothing in front, or something soft that soaks up the sound).
    # Just like your own distance driver from Week 2, on different pins: it sends a
    # "ping!" too high to hear, and times the echo. Sound takes about 58 microseconds
    # to go 1 cm and back. Closer than about 4 cm, it can't tell.
    pin14.write_digital(0)
    utime.sleep_us(2)
    pin14.write_digital(1)
    utime.sleep_us(10)
    pin14.write_digital(0)
    echo = time_pulse_us(pin15, 1, 35000)
    if echo < 0:
        return 0
    return echo // 58


def light():
    # (left, right): how bright each light sensor's side is, 0 (dark) to 1023.
    return pin1.read_analog(), pin0.read_analog()


stop()
lights_off()
