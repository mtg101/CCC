# Demo: lights show, a dance with lights and music. Press A to dance, B to stop
# (it finishes the move it's on). Give it about half a metre of floor all round.
# Needs minicar.py added to the project. From Catford Coding Club. GPL-3.0-or-later.
from microbit import *
import minicar
import music

RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
PURPLE = (255, 0, 255)
YELLOW = (255, 200, 0)
OFF = (0, 0, 0)

# Each step: the left and right wheels' speeds, the two headlights, a note, how long (ms)
DANCE = [
    (40, 40, GREEN, GREEN, "C5", 400),       # forward
    (-40, -40, BLUE, BLUE, "E5", 400),       # back
    (-50, 50, PURPLE, OFF, "G5", 300),       # wiggle left
    (50, -50, OFF, PURPLE, "G5", 300),       # wiggle right
    (-50, 50, PURPLE, OFF, "G5", 300),
    (50, -50, OFF, PURPLE, "G5", 300),
    (60, -60, RED, YELLOW, "C6", 1200),      # spin
    (0, 0, YELLOW, RED, "C6", 400),          # pose
]


def dance():
    for left, right, left_light, right_light, note, ms in DANCE:
        minicar.drive(left, right)
        minicar.lights(left_light, right_light)
        display.show(Image.MUSIC_QUAVER if left == right else Image.MUSIC_QUAVERS)
        music.play(note + ":1", wait=False)
        sleep(ms)
        if button_b.was_pressed():
            return False
    return True


while True:
    display.show(Image.ARROW_N)   # waiting: press A
    while not button_a.was_pressed():
        sleep(20)
    while dance():
        pass
    minicar.stop()
    minicar.lights_off()
