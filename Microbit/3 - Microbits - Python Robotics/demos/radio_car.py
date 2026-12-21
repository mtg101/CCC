# Demo: radio remote, the car's half. Goes on the car's micro:bit; remote.py goes on
# another micro:bit, the remote. Tilt the remote to drive. The car stops by itself if
# it hears nothing for half a second (out of range, or the remote's switched off).
# Needs minicar.py added to the project. From Catford Coding Club. GPL-3.0-or-later.
from microbit import *
import minicar
import radio

GROUP = 42   # the same number as the remote's; change both if another robot's near
SPEED = 50

radio.config(group=GROUP)
radio.on()

MOVES = {
    "F": (SPEED, SPEED, Image.ARROW_N),
    "B": (-SPEED, -SPEED, Image.ARROW_S),
    "L": (-SPEED, SPEED, Image.ARROW_W),
    "R": (SPEED, -SPEED, Image.ARROW_E),
}

last_heard = running_time()
display.show(Image.SQUARE_SMALL)
while True:
    message = radio.receive()
    if message in MOVES:
        left, right, arrow = MOVES[message]
        minicar.drive(left, right)
        minicar.lights((0, 255, 0), (0, 255, 0))
        display.show(arrow)
        last_heard = running_time()
    elif message == "S":
        minicar.stop()
        minicar.lights_off()
        display.show(Image.SQUARE_SMALL)
        last_heard = running_time()
    if running_time() - last_heard > 500:   # lost the remote: stop
        minicar.stop()
        minicar.lights((255, 0, 0), (255, 0, 0))
        display.show(Image.NO)
    sleep(10)
