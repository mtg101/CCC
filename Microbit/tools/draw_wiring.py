"""Draw the wiring diagrams for the micro:bit courses: an SVG, plus a PNG made from it, for each one.

    python Microbit/tools/draw_wiring.py

Each diagram goes in its own course's diagrams/ folder:

micro:bits: Blocks to Python, 1 - Microbits - Blocks to Python/diagrams/:
    xmas_microbit_power     Light strip: 30 lights on crocodile clips, powered by the micro:bit (Weeks 2 and 5)
    xmas_rainbow            The same, animated (a GIF): a rainbow chase along the lights (christmas_lights.md, Step 2)
    fruit_piano             Week 2: the fruit piano: crocodile clips from pins 1, 2 and GND onto fruit
    door_sensor             Week 2: the door sensor (and its magnet) on crocodile clips from pin 2 and GND
    strip_test              Testing a whole strip: a JST lead on its plug, the wires' ends stripped (device_tests.md)
    techno_bit_strip        The Techno:bit tracker's light strip: the same strip, data on pin 1 (techno_bit_extras.md)
    techno_bit_speaker      The Techno:bit tracker's louder speaker: pin 0 and GND onto an aux plug (techno_bit_extras.md)

micro:bits: micro:bit to Pico, 2 - Microbits - Microbit to Pico/diagrams/:
    breadboard_inside       Week 1: which holes are joined inside a breadboard
    one_led                 Week 1: one LED on the breakout's breadboard
    traffic_lights          Week 1: red, amber and green LEDs
    crossing                Week 1: the traffic lights, plus a crossing button
    knob                    An LED and a knob (potentiometer) (not on a page now; Week 1 uses rgb_knob)
    rgb_knob                Week 1: an RGB (colour-mixing) LED, plus the knob
    oled                    Week 2 (and 5 and 6): an I2C OLED screen
    strip_distance          The light strip on the breadboard, drawn with the distance sensor (not on a page now)
    controller              Week 2: a game controller: the screen and four buttons (built in steps)
    distance_screen         How far away? The distance sensor and the screen (not on a page now: dropped 21 December 2026)
    distance_oled           How far? The distance sensor and the screen, on the rails (not on a page now)
    pir_oled                Motion: a PIR sensor and the screen (not on a page now)
    alarm_oled              Week 6: the burglar alarm: a PIR, a door sensor and the screen (built in steps)
    reed_oled               A door sensor (a magnetic contact switch) and the screen (not on a page now)
    ir_oled                 Week 5: remote control hacking: an infrared receiver, an infrared LED and the screen (built in steps)

Step by step: a big circuit is also drawn as steps (STEPS, below), so students build it a few wires at a time
instead of facing the finished tangle at once. Each step shows the wires already in faded, and the new ones glowing:
    controller_step1 to 3    Week 2: the buttons, a pin for each, then each one's other side to the − line
    ir_oled_step1 to 3       Week 5: the power moves to the rails, the receiver, then the infrared LED
    alarm_oled_step1 to 2    Week 6: the PIR, then the door sensor
The handouts show the steps, and the finished diagram too.

Why a script: each circuit is a short list of parts and wires (below), so changing a diagram means changing a
few lines, and git shows exactly what changed. Based on tools/draw_breadboard.py in the first_microbit_breadboard
project. The breadboard circuits use the Kitronik 5609 breakout and breadboard; the tree lights clip straight onto
the micro:bit's big pins (0, 1, 2, 3V, GND), with no breakout board.

How to say where things go:
    "j12"        breadboard hole: row letter (a-j) then column number (1-30)
    "top-12"     the top power rail's minus row, under column 12 ("top+12" the plus row; "bot-" / "bot+" the
                 bottom rail). Rail holes come in groups of five, so columns 6, 12, 18, 24 and 30 have none.
    "0", "GND"   one of the micro:bit's big pins: "0", "1", "2", "3V", "GND"
    "P8", "0V"   with the breakout: one of its header pins ("0V2" is the second 0V pin)
    (x, y)       a point in the picture, for parts that aren't on a breadboard

The PNG is made by Edge or Chrome in headless mode (no window). Plain Python 3, nothing to install.
"""

import shutil
import subprocess
import tempfile
import time
import sys
from pathlib import Path

# ---------------------------------------------------------------------------------------------------------------
# The circuits. Change these to change the pictures.
# ---------------------------------------------------------------------------------------------------------------

# micro:bit to Pico Week 1: just the red LED, in the same holes it keeps in the traffic lights, which only add amber and green.
ONE_LED = {
    "title": "Blink one LED",
    "breadboard": True,
    "breakout": True,
    "leds": [
        # anode = the long leg (+), cathode = the short leg (-), on the flat side of the LED.
        {"anode": "h3", "cathode": "h4", "colour": "red", "label": "red"},
    ],
    "resistors": [
        {"from": "i4", "to": "top-4"},
    ],
    "wires": [
        {"from": "P0", "to": "j3", "colour": "red", "clip": "none"},
        {"from": "0V", "to": "top-22", "colour": "black", "clip": "none"},
    ],
    "notes": [
        ("red", "Pin 0 to j3. The red LED's long leg (+) is in h3, in the same line of holes."),
        ("black", "0V (the breakout's name for GND) to the blue − line at the top."),
        (None, "A resistor from i4 (the LED's short leg's line of holes) up to that − line."),
        ("LED", "Long leg (+) on the left, towards the pin. Short leg (−), on the flat side, on the right."),
        (None, "The LED only works one way round. Not lighting? Flip it round."),
    ],
    "shaded_note": True,
}

# micro:bit to Pico Week 1, traffic lights. The Kitronik 5609 prototyping system: the micro:bit plugs into its edge connector breakout,
# with a half-size breadboard beside it. Jumper wires from the breakout's pins to the breadboard.
TRAFFIC_LIGHTS = {
    "title": "Traffic lights: three LEDs on the breadboard",
    "breadboard": True,
    "breakout": True,
    "leds": [
        # anode = the long leg (+), cathode = the short leg (-), on the flat side of the LED.
        {"anode": "h3", "cathode": "h4", "colour": "red", "label": "red"},
        {"anode": "h10", "cathode": "h11", "colour": "amber", "label": "amber"},
        {"anode": "h16", "cathode": "h17", "colour": "green", "label": "green"},
    ],
    "resistors": [
        {"from": "i4", "to": "top-4"},
        {"from": "i11", "to": "top-11"},
        {"from": "i17", "to": "top-17"},
    ],
    "wires": [
        {"from": "P0", "to": "j3", "colour": "red", "clip": "none"},
        {"from": "P1", "to": "j10", "colour": "yellow", "clip": "none"},
        {"from": "P2", "to": "j16", "colour": "green", "clip": "none"},
        {"from": "0V", "to": "top-22", "colour": "black", "clip": "none"},
    ],
    "notes": [
        ("red", "Pin 0 to j3. The red LED's long leg (+) is in h3, in the same line of holes."),
        ("yellow", "Pin 1 to j10, for the amber LED (long leg in h10)."),
        ("green", "Pin 2 to j16, for the green LED (long leg in h16)."),
        ("black", "0V (the breakout's name for GND) to the blue − line at the top. Each LED's short leg (−)"),
        (None, "has a resistor from its line of holes up to that − line."),
        ("LED", "Long leg (+) on the left, towards the pin. Short leg (−), on the flat side, on the right."),
        (None, "The micro:bit plugs into the Kitronik breakout: short jumper wires, no crocodile clips."),
    ],
    "shaded_note": True,
}


# The button: a tall tactile switch across the middle gap. Its legs in e20 and f20 are always joined, and so are
# e22 and f22; pressing it joins column 20 to column 22. Pin 8 has its pull set to up, so it reads 1, and pressing
# the button joins it to 0V, so it reads 0.
BUTTON = {"legs": ["f20", "f22", "e20", "e22"]}
BUTTON_WIRES = [
    {"from": "P8", "to": "j20", "colour": "blue", "clip": "none"},
    {"from": "j22", "to": "top-22", "colour": "black", "clip": "none"},
]
BUTTON_NOTES = [
    ("blue", "Pin 8 to j20, one side of the button."),
    ("black", "A short wire from j22, the button's other side, to the − line (0V)."),
    (None, "The button sits across the middle gap, with its legs in e20, f20, e22 and f22. Press it firmly in."),
]

ONE_LED_0V = {"from": "0V", "to": "top-14", "colour": "black", "clip": "none"}

CROSSING = {
    "title": "Pedestrian crossing: traffic lights and a button",
    "breadboard": True,
    "breakout": True,
    "leds": TRAFFIC_LIGHTS["leds"],
    "resistors": TRAFFIC_LIGHTS["resistors"],
    "button": BUTTON,
    "wires": TRAFFIC_LIGHTS["wires"][:3] + [ONE_LED_0V] + BUTTON_WIRES,
    "notes": [
        (None, "The traffic lights stay as they were: pins 0, 1 and 2 to the red, amber and green LEDs."),
        ("black", "0V (the breakout's name for GND) to the blue − line at the top."),
    ] + BUTTON_NOTES,
    "shaded_note": True,
}

# Week 6's combination dial: the LED from Week 1, plus a knob (a 10K potentiometer, legs in a row) on pin 1.
KNOB = {
    "title": "A knob (potentiometer) and an LED",
    "breadboard": True,
    "breakout": True,
    "leds": ONE_LED["leds"],
    "resistors": ONE_LED["resistors"],
    "knob": {"legs": ["f19", "f21", "f23"]},
    "wires": [
        ONE_LED["wires"][0], ONE_LED_0V,
        {"from": "3V", "to": "j19", "colour": "orange", "clip": "none"},
        {"from": "P1", "to": "j21", "colour": "green", "clip": "none"},
        {"from": "j23", "to": "top-23", "colour": "black", "clip": "none"},
    ],
    "notes": [
        ("red", "Pin 0 to j3, the red LED's long leg (h3), as in Week 1. 0V to the − line."),
        ("orange", "3V to j19, one outside leg of the knob."),
        ("green", "Pin 1 to j21, the knob's middle leg. This is the one that changes as you turn it."),
        ("black", "A short wire from j23, the knob's other outside leg, to the − line (0V)."),
        (None, "The knob's three legs go in f19, f21 and f23. Check yours: some have legs closer together."),
    ],
    "shaded_note": True,
}

# micro:bit to Pico Week 1, colour mixing: the single red LED comes out, and an RGB LED goes in. It's common cathode:
# four legs, in the order red, − (the longest), green, blue. Its legs sit in the bottom half (d8 to d11), and each
# colour's resistor jumps the middle gap from that colour's pin wire, so all three have their own resistor. The
# common leg goes to the bottom − line, joined to the top one at the left-hand end. The knob stays from earlier.
RGB_KNOB = {
    "title": "Mix any colour: an RGB LED and the knob",
    "breadboard": True,
    "breakout": True,
    "rgb": {"legs": ["d8", "d9", "d10", "d11"]},
    "resistors": [
        {"from": "h8", "to": "e8"},
        {"from": "h10", "to": "e10"},
        {"from": "h11", "to": "e11"},
    ],
    "knob": KNOB["knob"],
    "wires": [
        {"from": "P13", "to": "j8", "colour": "red", "clip": "none"},
        {"from": "P14", "to": "j10", "colour": "green", "clip": "none"},
        {"from": "P15", "to": "j11", "colour": "blue", "clip": "none"},
        {"from": "a9", "to": "bot-9", "colour": "black", "clip": "none"},
        {"from": "top-2", "to": "bot-2", "colour": "black", "clip": "none"},
        ONE_LED_0V,
        {"from": "3V", "to": "j19", "colour": "orange", "clip": "none"},
        {"from": "P1", "to": "j21", "colour": "purple", "clip": "none"},
        {"from": "j23", "to": "top-23", "colour": "black", "clip": "none"},
    ],
    "notes": [
        ("red", "Pin 13 to j8. A resistor jumps the gap from h8 to e8, in line with the LED's red leg (d8)."),
        ("green", "Pin 14 to j10, and a resistor from h10 to e10, for the green leg (d10)."),
        ("blue", "Pin 15 to j11, and a resistor from h11 to e11, for the blue leg (d11)."),
        ("black", "The LED's longest leg (d9) is −: a short wire from a9 to the bottom − line. A long one on"),
        (None, "the left joins the bottom − line to the top one, and 0V goes to the top − line."),
        ("orange", "The knob's three legs in f19, f21 and f23: 3V to j19, one outside leg."),
        ("purple", "Pin 1 to j21, the knob's middle leg: the one that changes as you turn it."),
        ("black", "A short wire from j23, the knob's other outside leg, to the − line (0V)."),
        ("warn", "Check your LED's legs: the longest is −. Ours go red, −, green, blue. Is yours different?"),
    ],
    "shaded_note": True,
}

# The ultrasonic distance sensor (a 3 V one: Adafruit's RCWL-1601), standing up in row f, facing out over the
# bottom half of the breadboard. The light strip alarm below uses it.
SONAR = {"pins": ["f20", "f21", "f22", "f23"], "names": ["VCC", "TRIG", "ECHO", "GND"]}

STRIP_LEDS = 8

# Not on a page now (it was Python Hackers' Week 6 vault alarm light, until 21 December 2026): the distance sensor, plus a short light strip (from Blocks to
# Python) on pin 0. The jumper wires in the strip converter's plug push straight into the breadboard (white not used): data into the bottom half, power
# and GND into the bottom rails. A short wire jumps the middle gap to join pin 0 to the data line, and two long wires
# at the left-hand end join the bottom rails to the top ones (3V on the top +, 0V on the top −).
STRIP_DISTANCE = {
    "title": "The alarm: a distance sensor and a light strip",
    "breadboard": True,
    "breakout": True,
    "sonar": SONAR,
    "strip": {"x": 78, "y": 1080, "leds": STRIP_LEDS,
              "more": True,
              "label": "A light strip: the jumper wires in its converter pushed into the breadboard"},
    "wires": [
        {"from": "P0", "to": "j5", "colour": "green", "clip": "none"},
        {"from": "f5", "to": "e5", "colour": "green", "clip": "none"},
        {"from": "STRIP_DIN", "to": "a5", "colour": "yellow", "clip": "none"},
        {"from": "3V", "to": "j20", "colour": "orange", "clip": "none"},
        {"from": "i20", "to": "top+19", "colour": "red", "clip": "none"},
        {"from": "top+2", "to": "bot+2", "colour": "red", "clip": "none"},
        {"from": "STRIP_5V", "to": "bot+4", "colour": "red", "clip": "none"},
        {"from": "0V", "to": "top-14", "colour": "black", "clip": "none"},
        {"from": "top-1", "to": "bot-1", "colour": "black", "clip": "none"},
        {"from": "STRIP_GND", "to": "bot-8", "colour": "black", "clip": "none"},
        {"from": "P1", "to": "j21", "colour": "purple", "clip": "none"},
        {"from": "P2", "to": "j22", "colour": "blue", "clip": "none"},
        {"from": "j23", "to": "top-23", "colour": "black", "clip": "none"},
    ],
    "notes": [
        ("green", "Pin 0 to j5. A short wire jumps the middle gap from f5 to e5."),
        ("yellow", "The jumper in the converter's yellow (data) hole goes in a5. Its white hole stays empty."),
        ("orange", "3V to j20, the sensor's VCC. A short red wire from i20 to the top + line."),
        ("red", "A long wire joins the top + line to the bottom + line. The strip's 5V wire goes in the bottom + line."),
        ("black", "0V to the top − line, and a long wire joins it to the bottom − line, where the strip's GND goes."),
        ("purple", "Pin 1 to j21 (TRIG), pin 2 to j22 (ECHO), and j23 (GND) to the top − line."),
        ("warn", "Check the converter's colours on the first one: yellow data, red power, black GND."),
        (None, "The strip runs from the micro:bit's 3V: keep its brightness at 40 or less."),
    ],
    "shaded_note": True,
}


# Tree lights: a whole strip (30 lights; 6 drawn, then dots), with a 3-pin JST lead plugged onto its own plug (December 2026: in place of
# the converter and jumper wires), the lead's wires stripped at the ends for the crocodile clips. Our strip's lead, across its plug: white GND, green data in the middle,
# red power. Powered by the micro:bit itself, from its 3V pin: no breakout, no extra power supply.
# Each wire's pin sits right under the micro:bit pin it's clipped to.
XMAS_3V = {
    "title": "Tree lights: a light strip on crocodile clips",
    "breadboard": False,
    "strip": {"x": 190, "y": 900, "leds": 6, "jst": {"gap": 160, "plug": ["CABLE_5V", "CABLE_DIN", "CABLE_GND"]},
              "cable": {"CABLE_5V": ("5V", "red", "3V"), "CABLE_DIN": ("DIN", "green", "1"),
                        "CABLE_GND": ("GND", "white", "GND")},
              "more": True, "label": "Light strip: 30 lights"},
    "wires": [
        {"from": "1", "to": "CABLE_DIN", "colour": "green", "clip": "both"},
        {"from": "3V", "to": "CABLE_5V", "colour": "red", "clip": "both"},
        {"from": "GND", "to": "CABLE_GND", "colour": "black", "clip": "both"},
    ],
    "notes_head": "The crocodile clips",
    "notes": [
        (None, "A JST lead plugged onto the strip's input plug, its wires' ends stripped bare."),
        ("green", "Pin 1 to the green wire, the middle one (DIN: data in, for your code). Not pin 0: sound comes out of pin 0."),
        ("red", "3V to the red wire (5V). The lights run happily on 3 V, just a bit dimmer."),
        ("black", "GND to the white wire (GND)."),
        (None, "No extra power: the micro:bit's USB cable or battery pack powers the lights too."),
        (None, "All 30 lights, at brightness 40 or less."),
        ("warn", "Clip on firmly, right round the rings: a loose clip makes the lights show only red."),
    ],
}

# Testing a whole strip: the strip's own 3-pin plug, a 3-pin JST lead plugged onto it, and the lead's wires,
# stripped at the ends, for the crocodile clips to grip.
STRIP_TEST = {
    "title": "Testing a strip: the JST lead",
    "width": 980,      # the strip sits further right than the tree lights' one: room for its end
    "breadboard": False,
    "strip": {"x": 300, "y": 900, "leds": 5, "jst": {"gap": 210, "plug": ["CABLE_5V", "CABLE_DIN", "CABLE_GND"]}, "more": True,
              "cable": {"CABLE_5V": ("power", "red", "3V"), "CABLE_DIN": ("data", "green", "1"),
                        "CABLE_GND": ("GND", "white", "GND")},
              "label": "The light strip, still whole (30 lights)"},
    "wires": [
        {"from": "1", "to": "CABLE_DIN", "colour": "green", "clip": "both"},
        {"from": "3V", "to": "CABLE_5V", "colour": "red", "clip": "both"},
        {"from": "GND", "to": "CABLE_GND", "colour": "black", "clip": "both"},
    ],
    "notes_head": "Putting it together",
    "notes": [
        (None, "1. Plug the JST lead onto the strip's input plug (the arrows on the strip point away from it)."),
        (None, "2. The lead's wire ends are stripped bare, ready for the clips."),
        ("green", "3. Pin 1 to the green wire, the middle one (data)."),
        ("red", "4. 3V to the red wire (power)."),
        ("black", "5. GND to the white wire."),
        ("warn", "Go by the strip's labels if your lead's colours differ. Clip on firmly."),
        (None, "Brightness 40 or less: the micro:bit's 3V powers the lights."),
    ],
}

# Blocks to Python Week 2: the fruit piano. Crocodile clips from the big pins bite the fruit's skin; you hold the GND
# orange, tap another fruit, and the current goes through you.
FRUIT_PIANO = {
    "title": "The fruit piano: crocodile clips onto fruit",
    "breadboard": False,
    "fruits": [
        {"kind": "banana", "x": 300, "y": 640, "label": "banana: tap it"},
        {"kind": "orange", "x": 470, "y": 640, "label": "orange: tap it"},
        {"kind": "orange", "x": 700, "y": 640, "label": "orange: hold it in one hand"},
    ],
    "wires": [
        {"from": "1", "to": "FRUIT0", "colour": "green", "clip": "both"},
        {"from": "2", "to": "FRUIT1", "colour": "blue", "clip": "both"},
        {"from": "GND", "to": "FRUIT2", "colour": "black", "clip": "both"},
    ],
    "notes_head": "The crocodile clips",
    "notes": [
        ("green", "Pin 1 to the banana: on pin P1 pressed plays a note."),
        ("blue", "Pin 2 to the other orange: on pin P2 pressed plays another."),
        ("black", "GND to an orange you hold in one hand. Tap a fruit with the other: the circuit goes through you."),
        (None, "The clips only bite the skin (a pinched-up fold of peel): nothing goes into the fruit."),
        (None, "A third note needs no clip: the gold logo feels your finger (on logo pressed)."),
    ],
}

# Blocks to Python Week 2: the door sensor (a sealed MC-38: two bare wires, either way round, and a separate magnet),
# on crocodile clips from pin 2 (the strip keeps pin 1) and GND.
DOOR_SENSOR = {
    "title": "The door sensor: crocodile clips from pin 2 and GND",
    "breadboard": False,
    "door": {"x": 542, "y": 760, "pins": ["2", "GND"]},
    "wires": [
        {"from": "2", "to": "DOOR0", "colour": "blue", "clip": "both"},
        {"from": "GND", "to": "DOOR1", "colour": "black", "clip": "both"},
    ],
    "notes_head": "The crocodile clips",
    "notes": [
        ("blue", "Pin 2 (the middle big pin) to one of the sensor's wires, on the bare metal at its end."),
        ("black", "GND (the big pin on the right) to the other wire."),
        (None, "Either way round works: the switch inside doesn't mind which wire is which."),
        (None, "The magnet has no wires. Lined up beside the sensor, close, it shuts the switch: the door's shut."),
        (None, "Pin 2, not pin 1: the light strip keeps pin 1."),
        ("warn", "Clip onto the bare metal, firmly, not the white plastic."),
    ],
}

# The tree lights again, animated: a rainbow chase along the strip (christmas_lights.md's Step 2), drawn as a GIF.
XMAS_RAINBOW = dict(XMAS_3V, frames=12, frame_ms=120)

# The Techno:bit tracker's light strip (Microbit/techno_bit_extras.md): the tree lights' strip, but data on pin 1,
# because the tracker's player sends its sound out of pin 0 too.
TECHNO_BIT_STRIP = {
    "title": "Techno:bit: a light strip that plays along",
    "breadboard": False,
    "strip": {"x": 190, "y": 900, "leds": 6, "jst": {"gap": 160, "plug": ["CABLE_5V", "CABLE_DIN", "CABLE_GND"]},
              "cable": {"CABLE_5V": ("5V", "red", "3V"), "CABLE_DIN": ("DIN", "green", "1"),
                        "CABLE_GND": ("GND", "white", "GND")},
              "more": True, "label": "Light strip: up to 30 lights"},
    "wires": [
        {"from": "1", "to": "CABLE_DIN", "colour": "green", "clip": "both"},
        {"from": "3V", "to": "CABLE_5V", "colour": "red", "clip": "both"},
        {"from": "GND", "to": "CABLE_GND", "colour": "black", "clip": "both"},
    ],
    "notes_head": "The crocodile clips",
    "notes": [
        (None, "A JST lead plugged onto the strip's input plug, its wires' ends stripped bare."),
        ("green", "Pin 1 to the green wire, the middle one (DIN). Not pin 0: the music comes out of pin 0."),
        ("red", "3V to the red wire (5V)."),
        ("black", "GND to the white wire (GND)."),
        ("warn", "Clip on firmly, right round the rings: a loose clip makes the lights show only red."),
        (None, "The tracker's player keeps the lights dim, so the micro:bit can power them."),
    ],
}

# The Techno:bit tracker's louder speaker (Microbit/techno_bit_extras.md): the micro:bit sends its sound out of pin 0
# as well as its own speaker, so two crocodile clips onto an aux cable's plug take it to a speaker's AUX IN.
TECHNO_BIT_SPEAKER = {
    "title": "Techno:bit: a louder speaker on two crocodile clips",
    "breadboard": False,
    "aux": {"x": 220, "y": 640},
    "wires": [
        {"from": "0", "to": "AUX_TIP", "colour": "green", "clip": "both"},
        {"from": "GND", "to": "AUX_SLEEVE", "colour": "black", "clip": "both"},
    ],
    "notes_head": "The crocodile clips",
    "notes": [
        ("warn", "Turn the speaker's volume right down first, and switch it to AUX."),
        ("black", "GND to the plug's sleeve (the long metal part by the handle). Clip GND first."),
        ("green", "Pin 0 to the plug's tip (the very end): the sound."),
        (None, "The ring in between isn't used. Don't let the two clips touch."),
        (None, "Play the song, then turn the speaker up slowly. The micro:bit's own speaker plays too."),
        (None, "Headphones clip on the same way (one ear only). Hold them away from your ears at first."),
    ],
}

# Inside a breadboard: no micro:bit, no parts, just which holes are joined.
BREADBOARD_INSIDE = {
    "title": "Inside a breadboard: which holes are joined",
    "microbit": False,
    "breadboard": True,
    "demo": True,
    "wires": [],
    "notes_head": "How the holes are joined",
    "notes": [
        (None, "Every numbered line of five holes is joined inside: f–j in the top half, a–e in the bottom half."),
        (None, "Two legs in the same line of five are connected, so an LED's two legs go in different lines."),
        (None, "The long + and − lines along the edges are joined all the way along. We use the − line for GND (0V)."),
        (None, "Every hole has a name: its letter and its number, like d18."),
    ],
}

# micro:bit to Pico Week 2 (and 5): a 0.96" I2C OLED screen on the breadboard. Its pins sit in row f, and the screen lies over the
# bottom half. Pins 19 (SCL) and 20 (SDA) need hammer headers tapped into the breakout first: no soldering, ever.
OLED = {
    "screen": ["Hello!"],     # what the screen shows in the picture: what this circuit's program puts on it
    "title": "The OLED screen",
    "breadboard": True,
    "breakout": True,
    "headers_19_20": True,
    "oled": {"pins": ["f24", "f25", "f26", "f27"], "names": ["GND", "VCC", "SCL", "SDA"]},
    "wires": [
        {"from": "0V", "to": "j24", "colour": "black", "clip": "none"},
        {"from": "3V", "to": "j25", "colour": "red", "clip": "none"},
        {"from": "P19", "to": "j26", "colour": "yellow", "clip": "none"},
        {"from": "P20", "to": "j27", "colour": "blue", "clip": "none"},
    ],
    "notes": [
        ("black", "0V (the breakout's name for GND) to j24, the screen's GND."),
        ("red", "3V to j25, the screen's VCC (power)."),
        ("yellow", "Pin 19 to j26, the screen's SCL (the clock)."),
        ("blue", "Pin 20 to j27, the screen's SDA (the data)."),
        ("warn", "Read the labels on your screen: the pin order varies. GND and VCC swapped can break it."),
        (None, "Pins 19 and 20 need hammer headers tapped into the breakout first (an assistant job, no soldering)."),
    ],
    "shaded_note": True,
}

# The screen, wired as in OLED, used by the circuits below. 3V and 0V go to the top rails, so a sensor can share them.
OLED_PART = OLED["oled"]
OLED_ON_RAILS = [
    {"from": "3V", "to": "top+21", "colour": "red", "clip": "none"},
    {"from": "0V", "to": "top-22", "colour": "black", "clip": "none"},
    {"from": "top+25", "to": "j25", "colour": "red", "clip": "none"},
    {"from": "j24", "to": "top-23", "colour": "black", "clip": "none"},
    {"from": "P19", "to": "j26", "colour": "yellow", "clip": "none"},
    {"from": "P20", "to": "j27", "colour": "blue", "clip": "none"},
]
OLED_ON_RAILS_NOTES = [
    ("red", "3V to the top + line, and a short wire from that line to j25, the screen's VCC (power)."),
    ("black", "0V (the breakout's name for GND) to the top − line, and a short wire from j24 (GND) to it."),
    ("yellow", "The screen as before: pin 19 to j26 (SCL, the clock), pin 20 to j27 (SDA, the data)."),
]

# micro:bit to Pico Week 2: a game controller: the screen, plus four buttons across the middle gap (each like the
# crossing button). Each button's other side goes to the top − line, fed by the second 0V pin (the first 0V stays on j24, as in the quick win).
def _button(col, name):
    return {"legs": [f"f{col}", f"f{col + 2}", f"e{col}", f"e{col + 2}"], "label": name}


CONTROLLER = {
    "screen": "sketch",     # what the screen shows in the picture: what this circuit's program puts on it
    "title": "A game controller: the screen and four buttons",
    "breadboard": True,
    "breakout": True,
    "headers_19_20": True,
    "oled": OLED_PART,
    "buttons": [_button(2, "left"), _button(7, "up"), _button(12, "down"), _button(17, "right")],
    "wires": [
        {"from": "P13", "to": "j2", "colour": "green", "clip": "none"},
        {"from": "P14", "to": "j7", "colour": "purple", "clip": "none"},
        {"from": "P15", "to": "j12", "colour": "orange", "clip": "none"},
        {"from": "P16", "to": "j17", "colour": "white", "clip": "none"},
        {"from": "j4", "to": "top-4", "colour": "black", "clip": "none"},
        {"from": "j9", "to": "top-9", "colour": "black", "clip": "none"},
        {"from": "j14", "to": "top-14", "colour": "black", "clip": "none"},
        {"from": "j19", "to": "top-19", "colour": "black", "clip": "none"},
        {"from": "0V", "to": "j24", "colour": "black", "clip": "none"},
        {"from": "0V2", "to": "top-22", "colour": "black", "clip": "none"},
        {"from": "3V", "to": "j25", "colour": "red", "clip": "none"},
        {"from": "P19", "to": "j26", "colour": "yellow", "clip": "none"},
        {"from": "P20", "to": "j27", "colour": "blue", "clip": "none"},
    ],
    "notes": [
        (None, "The screen as before: 0V to j24, 3V to j25, pin 19 to j26, pin 20 to j27."),
        ("green", "Pin 13 to j2, one side of the left button (legs in e2, f2, e4 and f4)."),
        ("purple", "Pin 14 to j7, the up button (e7, f7, e9, f9)."),
        ("orange", "Pin 15 to j12, the down button (e12, f12, e14, f14)."),
        ("white", "Pin 16 to j17, the right button (e17, f17, e19, f19)."),
        ("black", "Short wires from j4, j9, j14 and j19 (each button's other side) to the top − line."),
        ("black", "The second 0V pin (the breakout's name for GND) to the top − line."),
        (None, "Each button sits across the middle gap: legs in e and f, two columns apart. Press them in firmly."),
    ],
    "shaded_note": True,
}

SENSOR_WARN = ("warn", "Read the labels on your sensor's pins: if the order's different, follow the labels.")

# Python Hackers Weeks 4 and 6: the screen, plus one sensor standing up in row f from column 10, facing out over the
# bottom half. Everything's powered from the top rails.
DISTANCE_OLED = {
    "screen": ["Distance: 42 cm"],     # what the screen shows in the picture: what this circuit's program puts on it
    "title": "How far? The distance sensor and the screen",
    "breadboard": True,
    "breakout": True,
    "headers_19_20": True,
    "oled": OLED_PART,
    "sonar": {"pins": ["f10", "f11", "f12", "f13"], "names": ["VCC", "TRIG", "ECHO", "GND"]},
    "wires": OLED_ON_RAILS + [
        {"from": "top+9", "to": "j10", "colour": "red", "clip": "none"},
        {"from": "P1", "to": "j11", "colour": "green", "clip": "none"},
        {"from": "P2", "to": "j12", "colour": "purple", "clip": "none"},
        {"from": "j13", "to": "top-13", "colour": "black", "clip": "none"},
    ],
    "notes": OLED_ON_RAILS_NOTES + [
        ("red", "A short wire from the top + line to j10, the sensor's VCC (power)."),
        ("green", "Pin 1 to j11, the sensor's TRIG: the micro:bit tells it to send a ping."),
        ("purple", "Pin 2 to j12, the sensor's ECHO: the sensor tells the micro:bit when the ping comes back."),
        ("black", "A short wire from j13, the sensor's GND, to the top − line."),
        SENSOR_WARN,
    ],
    "shaded_note": True,
}


# Not on a page now (micro:bit to Pico Week 2 until 21 December 2026): the screen as in the quick win (no rails yet), plus the distance sensor standing up in
# row f from column 10. Its power comes from the screen's VCC line (a short wire from i25), and its GND from the
# breakout's second 0V pin.
DISTANCE_SCREEN = {
    "screen": ["Distance: 42 cm"],     # what the screen shows in the picture: what this circuit's program puts on it
    "title": "How far away? The distance sensor and the screen",
    "breadboard": True,
    "breakout": True,
    "headers_19_20": True,
    "oled": OLED_PART,
    "sonar": {"pins": ["f10", "f11", "f12", "f13"], "names": ["VCC", "TRIG", "ECHO", "GND"]},
    "wires": OLED["wires"] + [
        {"from": "i25", "to": "j10", "colour": "red", "clip": "none", "arch": 34},   # arched up, clear of the holes
        {"from": "P1", "to": "j11", "colour": "green", "clip": "none"},
        {"from": "P2", "to": "j12", "colour": "purple", "clip": "none"},
        {"from": "0V2", "to": "j13", "colour": "black", "clip": "none"},
    ],
    "notes": [
        (None, "The screen as before: 0V to j24, 3V to j25, pin 19 to j26, pin 20 to j27."),
        ("red", "A wire from i25 (the screen's power line) to j10, the sensor's VCC: they share the 3V."),
        ("green", "Pin 1 to j11, the sensor's TRIG: the micro:bit tells it to send a ping."),
        ("purple", "Pin 2 to j12, the sensor's ECHO: the sensor tells the micro:bit when the ping comes back."),
        ("black", "The breakout's second 0V pin to j13, the sensor's GND."),
        SENSOR_WARN,
    ],
    "shaded_note": True,
}

PIR_OLED = {
    "screen": ["Movement!"],     # what the screen shows in the picture: what this circuit's program puts on it
    "title": "Motion: a PIR sensor and the screen",
    "breadboard": True,
    "breakout": True,
    "headers_19_20": True,
    "oled": OLED_PART,
    "module": {"pins": ["f10", "f11", "f12"], "names": ["VCC", "OUT", "GND"], "look": "pir", "name": "PIR",
               "label": "motion sensor (PIR), standing up, facing out"},
    "wires": OLED_ON_RAILS + [
        {"from": "top+9", "to": "j10", "colour": "red", "clip": "none"},
        {"from": "P8", "to": "j11", "colour": "green", "clip": "none"},
        {"from": "j12", "to": "top-13", "colour": "black", "clip": "none"},
    ],
    "notes": OLED_ON_RAILS_NOTES + [
        ("red", "A short wire from the top + line to j10, the sensor's VCC (power)."),
        ("green", "Pin 8 to j11, the sensor's OUT: it goes to 1 when something warm moves."),
        ("black", "A short wire from j12, the sensor's GND, to the top − line."),
        SENSOR_WARN,
    ],
    "shaded_note": True,
}

REED_OLED = {
    "width": 1130,     # room on the right for the door sensor (drawn off the breadboard)
    "screen": ["Door: open"],     # what the screen shows in the picture: what this circuit's program puts on it
    "title": "A door sensor and the screen",
    "breadboard": True,
    "breakout": True,
    "headers_19_20": True,
    "oled": OLED_PART,
    "reed": {"legs": ["f10", "f14"], "open": True},     # the screen says the door's open
    "wires": OLED_ON_RAILS + [
        {"from": "P12", "to": "j10", "colour": "green", "clip": "none"},
        {"from": "j14", "to": "top-14", "colour": "black", "clip": "none"},
    ],
    "notes": OLED_ON_RAILS_NOTES + [
        ("green", "Pin 12 to j10. A jumper wire in f10 and one in f14, for the door sensor's two leads."),
        ("black", "A short wire from j14 to the top − line (0V)."),
        (None, "Each lead's bare end goes in a crocodile clip, its other clip on a jumper's end (either way round)."),
        (None, "Its magnet (the other plastic block) near the sensor closes it, joining pin 12 to 0V, like a button."),
        (None, "The code sets pin 12's pull to up, as for the button: 1 when the magnet's away, 0 when it's near."),
    ],
    "shaded_note": True,
}

# The intruder alarm: the PIR and the door sensor together, with the screen.
ALARM_OLED = {
    "width": 1130,     # room on the right for the door sensor (drawn off the breadboard)
    "screen": ["INTRUDER!"],     # what the screen shows in the picture: what this circuit's program puts on it
    "title": "The intruder alarm: a PIR, a door sensor and the screen",
    "breadboard": True,
    "breakout": True,
    "headers_19_20": True,
    "oled": OLED_PART,
    "module": {"pins": ["f3", "f4", "f5"], "names": ["VCC", "OUT", "GND"], "look": "pir", "name": "PIR",
               "label": "PIR, standing up, facing out"},
    "reed": {"legs": ["f9", "f13"]},
    "wires": OLED_ON_RAILS + [
        {"from": "top+2", "to": "j3", "colour": "red", "clip": "none"},
        {"from": "P8", "to": "j4", "colour": "green", "clip": "none"},
        {"from": "j5", "to": "top-7", "colour": "black", "clip": "none"},
        {"from": "P12", "to": "j9", "colour": "purple", "clip": "none"},
        {"from": "j13", "to": "top-14", "colour": "black", "clip": "none"},
    ],
    "notes": OLED_ON_RAILS_NOTES + [
        ("red", "A short wire from the top + line to j3, the PIR's VCC (power)."),
        ("green", "Pin 8 to j4, the PIR's OUT: it goes to 1 when something warm moves."),
        ("black", "Short wires from j5 (the PIR's GND) and j13 (the door sensor's other side) to the top − line."),
        ("purple", "Pin 12 to j9. Jumper wires in f9 and f13; each door sensor lead clips onto one (crocodile clips)."),
        (None, "Its magnet near the sensor closes it: pin 12, pulled up, reads 0 when the door's shut."),
        ("warn", "Read the labels on the PIR's pins: if the order's different, follow the labels."),
    ],
    "shaded_note": True,
}

# Week 3, remote control hacking: the screen, an infrared receiver (Vishay TSOP38238, standing up, its dome facing
# out), and an infrared LED wired like Week 1's single LED, on pin 0 (sending needs an analog pin).
IR_OLED = {
    "screen": ["0x00F7C03F"],     # what the screen shows in the picture: what this circuit's program puts on it
    "title": "Remote control hacking: an infrared receiver, an infrared LED and the screen",
    "breakout_name_x": 460,       # pin 0's wire crosses the usual corner, so the board's name moves along
    "breadboard": True,
    "breakout": True,
    "headers_19_20": True,
    "oled": OLED_PART,
    "leds": [{"anode": "h3", "cathode": "h4", "colour": "infrared", "label": "infrared",
              "text": "infrared LED (940 nm)"}],
    "resistors": [{"from": "i4", "to": "top-4"}],
    "module": {"pins": ["f12", "f13", "f14"], "names": ["OUT", "GND", "VCC"], "look": "ir",
               "label": "IR receiver (TSOP38238)"},
    "wires": OLED_ON_RAILS + [
        {"from": "P0", "to": "j3", "colour": "green", "clip": "none"},
        {"from": "P8", "to": "j12", "colour": "purple", "clip": "none"},
        {"from": "j13", "to": "top-13", "colour": "black", "clip": "none"},
        {"from": "top+15", "to": "j14", "colour": "red", "clip": "none"},
    ],
    "notes": OLED_ON_RAILS_NOTES + [
        ("green", "Pin 0 to j3. The infrared LED's long leg (+) is in h3, its short leg (−) in h4."),
        (None, "A resistor from i4 (the short leg's line of holes) up to the top − line, as in Week 1."),
        ("purple", "Pin 8 to j12, the receiver's OUT."),
        ("black", "A short wire from j13, the receiver's GND, to the top − line."),
        ("red", "A short wire from the top + line to j14, the receiver's VCC (power)."),
        ("warn", "Read the receiver's legs: looking at the dome, OUT, GND, VCC. If yours is different, follow its datasheet."),
        (None, "Infrared is invisible to your eyes: a phone camera can often see the LED flicker when it sends."),
    ],
    "shaded_note": True,
}

BLOCKS = "1 - Microbits - Blocks to Python"
HACKERS = "2 - Microbits - Microbit to Pico"

# name: (course folder, circuit)
def steps(circuit, already, step_list):
    """One diagram per build step, so students never face the finished tangle at once. already: the indexes of
    wires that were in before step 1 (drawn faded). Each step: (what it adds, the indexes of its new wires, its
    notes, and the parts not in yet). The step's new wires glow, the ones before are faded."""
    done = list(already)
    out = []
    for number, (what, new, notes, without) in enumerate(step_list, 1):
        c = {k: v for k, v in circuit.items() if k not in without}
        c["title"] = f"Step {number} of {len(step_list)}: {what}"
        c["wires"] = [circuit["wires"][k] for k in done + list(new)]
        c["faded"] = set(range(len(done)))
        c["glow"] = set(range(len(done), len(done) + len(new)))
        c["notes"] = ([(None, "Faded wires are already in, from before. The glowing ones are new:")]
                      if done and new else []) + list(notes)
        c["notes_head"] = "This step"
        out.append(c)
        done += list(new)
    return out


CONTROLLER_STEPS = steps(CONTROLLER, [8, 10, 11, 12], [
    ("the four buttons", [], [
        (None, "Leave the screen in. Four buttons across the middle gap, each with legs in rows e and f:"),
        (None, "left in columns 2 and 4, up in 7 and 9, down in 12 and 14, right in 17 and 19. Press them in firmly."),
    ], []),
    ("a pin for each button", [0, 1, 2, 3], CONTROLLER["notes"][1:5], []),
    ("each button's other side to the − line", [4, 5, 6, 7, 9], [
        ("black", "Short wires from j4, j9, j14 and j19 (each button's other side) to the top − line."),
        ("black", "The breakout's second 0V pin to the top − line."),
    ], []),
])

IR_STEPS = steps(IR_OLED, [4, 5], [     # the screen's pin 19 and 20 wires stay as they were
    ("the power moves to the + and − lines", [0, 1, 2, 3], OLED_ON_RAILS_NOTES, ["leds", "resistors", "module"]),
    ("the infrared receiver", [7, 8, 9], [
        (None, "Push the receiver's three legs into f12, f13 and f14, its dome facing out over the bottom half."),
    ] + IR_OLED["notes"][5:9], ["leds", "resistors"]),
    ("the infrared LED", [6], [IR_OLED["notes"][3], IR_OLED["notes"][4]], []),
])




ALARM_STEPS = steps(ALARM_OLED, [0, 1, 2, 3, 4, 5], [     # the screen and its power stay from Week 5
    ("the PIR", [6, 7, 8], [
        (None, "The screen and its power stay as they are. The PIR's pins go in f3, f4 and f5, standing up, facing out."),
        ALARM_OLED["notes"][3], ALARM_OLED["notes"][4],
        ("black", "A short wire from j5, the PIR's GND, to the top − line."),
        ALARM_OLED["notes"][8],
    ], ["reed"]),
    ("the door sensor", [9, 10], [
        ALARM_OLED["notes"][6],
        ("black", "A short wire from j13 (the door sensor's other side) to the top − line."),
        ALARM_OLED["notes"][7],
    ], []),
])
ALARM_STEPS[1]["reed"] = dict(ALARM_OLED["reed"], glow=True)     # its jumpers and crocodile leads are new too


# ---- Blocks to Python's breadboard stretches (More in Weeks 2, 3 and 5), on Kuro's two breadboards ----

# Week 2: a motion sensor for the remote alarm. Just the PIR: no screen, and its power straight from the breakout.
MOTION_SENSOR = {
    "title": "A motion sensor (PIR) for your alarm",
    "breadboard": True,
    "breakout": True,
    "module": {"pins": ["f10", "f11", "f12"], "names": ["VCC", "OUT", "GND"], "look": "pir", "name": "PIR",
               "label": "motion sensor (PIR), standing up, facing out"},
    "wires": [
        {"from": "3V", "to": "j10", "colour": "red", "clip": "none"},
        {"from": "P8", "to": "j11", "colour": "green", "clip": "none"},
        {"from": "0V", "to": "j12", "colour": "black", "clip": "none"},
    ],
    "notes": [
        ("red", "3V to j10, the sensor's VCC (power)."),
        ("green", "Pin 8 to j11, the sensor's OUT: it goes to 1 when something warm moves."),
        ("black", "0V (the breakout's name for GND) to j12, the sensor's GND."),
        SENSOR_WARN,
    ],
    "shaded_note": True,
}

# Week 3: the colour knob is micro:bit to Pico's circuit (RGB_KNOB), built in two steps: the knob, then the LED.
COLOUR_KNOB_STEPS = steps(RGB_KNOB, [], [
    ("the knob", [5, 6, 7, 8], [
        ("black", "0V (the breakout's name for GND) to the blue − line at the top."),
        RGB_KNOB["notes"][5], RGB_KNOB["notes"][6], RGB_KNOB["notes"][7],
    ], ["rgb", "resistors"]),
    ("the colour-changing LED", [0, 1, 2, 3, 4], RGB_KNOB["notes"][0:5] + [RGB_KNOB["notes"][8]], []),
])

# Week 5: the tiny screen, with a knob to draw a graph of. The knob sits at the left, clear of the screen.
SCREEN_KNOB = {
    "screen": ["Hello!"],
    "title": "The tiny screen, and a knob",
    "breadboard": True,
    "breakout": True,
    "headers_19_20": True,
    "oled": OLED_PART,
    "knob": {"legs": ["f5", "f7", "f9"]},
    "wires": OLED_ON_RAILS + [
        {"from": "top+5", "to": "j5", "colour": "orange", "clip": "none"},
        {"from": "P1", "to": "j7", "colour": "green", "clip": "none"},
        {"from": "j9", "to": "top-9", "colour": "black", "clip": "none"},
    ],
    "notes": OLED_ON_RAILS_NOTES + [
        ("orange", "The knob's three legs in f5, f7 and f9. A short wire from the top + line to j5, one outside leg."),
        ("green", "Pin 1 to j7, the knob's middle leg: the one that changes as you turn it."),
        ("black", "A short wire from j9, the knob's other outside leg, to the top − line."),
        ("warn", "Read the labels on your screen: the pin order varies. GND and VCC swapped can break it."),
    ],
    "shaded_note": True,
}
SCREEN_KNOB_STEPS = steps(SCREEN_KNOB, [], [
    ("the screen", [0, 1, 2, 3, 4, 5], OLED_ON_RAILS_NOTES + [SCREEN_KNOB["notes"][6]], ["knob"]),
    ("the knob", [6, 7, 8], SCREEN_KNOB["notes"][3:6], []),
])

# ---- The same three builds on the club's other breadboard: Kitronik's breadboard breakout (5664), which plugs
# across the middle gap of an ordinary half-size breadboard like a chip, in columns 2 to 12. Its 3V side (3V, P0
# to P8, GND) is in row f, and its other side (P20, P19, P16 down to P9, GND) in row e, so a wire to a pin goes
# in that pin's line of holes: g to j above the breakout, a to d below it. No micro:bit is drawn: it stands in
# the breakout's slot. ----
# NOT DRAWN (31 December 2026): the club's two breadboards both have Kitronik's ordinary breakout, so no page uses
# these. To draw them again, add them to DIAGRAMS (motion_sensor_plug, colour_knob_plug, screen_knob_plug,
# ir_receiver_plug, and the two step sets).
PLUG_TOP = ["3V", "P0", "P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "GND"]          # row f, columns 2 to 12
PLUG_BOTTOM = ["P20", "P19", "P16", "P15", "P14", "P13", "P12", "P11", "P10", "P9", "GND"]   # row e
PLUG_COL = 2
PLUG_NOTE = (None, "The green breakout sits across the middle gap, in columns 2 to 12. The micro:bit stands in it.")
PLUG_WARN = ("warn", "Read the names on your breakout: each wire starts in the line of holes beside its pin's name.")

MOTION_SENSOR_PLUG = {
    "title": "A motion sensor (PIR) for your alarm",
    "breadboard": True,
    "microbit": False,
    "plug": True,
    "module": {"pins": ["f16", "f17", "f18"], "names": ["VCC", "OUT", "GND"], "look": "pir", "name": "PIR",
               "label": "motion sensor (PIR), standing up, facing out"},
    "wires": [
        {"from": "j2", "to": "j16", "colour": "red", "clip": "none", "arch": 60},
        {"from": "i11", "to": "i17", "colour": "green", "clip": "none", "arch": 20},
        {"from": "h12", "to": "h18", "colour": "black", "clip": "none", "arch": 20},
    ],
    "notes": [
        PLUG_NOTE,
        ("red", "From j2 (3V's line of holes) to j16, the sensor's VCC (power)."),
        ("green", "From i11 (pin 8's line: P8) to i17, the sensor's OUT: it goes to 1 when something warm moves."),
        ("black", "From h12 (GND's line) to h18, the sensor's GND."),
        SENSOR_WARN,
        PLUG_WARN,
    ],
    "shaded_note": True,
}

# The colour knob: the LED's legs are in the top half (row g, its dome above them), and each colour's resistor
# jumps the gap down to the bottom half, where pins 13, 14 and 15 are. The knob is at the right, on the top half.
PLUG_POWER = [
    {"from": "j2", "to": "top+2", "colour": "red", "clip": "none"},
    {"from": "j12", "to": "top-11", "colour": "black", "clip": "none"},
]
PLUG_KNOB = [
    {"from": "top+22", "to": "j22", "colour": "orange", "clip": "none"},
    {"from": "i4", "to": "i24", "colour": "purple", "clip": "none", "arch": 60},
    {"from": "j26", "to": "top-26", "colour": "black", "clip": "none"},
]
PLUG_POWER_NOTES = [
    ("red", "From j2 (3V's line of holes) to the red + line at the top."),
    ("black", "From j12 (GND's line) to the blue − line at the top."),
]
PLUG_KNOB_NOTES = [
    ("orange", "The knob's three legs in f22, f24 and f26. A short wire from the top + line to j22, one outside leg."),
    ("purple", "From i4 (pin 1's line: P1) to i24, the knob's middle leg: the one that changes as you turn it."),
    ("black", "A short wire from j26, the knob's other outside leg, to the top − line."),
]
COLOUR_KNOB_PLUG = {
    "title": "Mix any colour: an RGB LED and the knob",
    "breadboard": True,
    "microbit": False,
    "plug": True,
    "rgb": {"legs": ["g15", "g16", "g17", "g18"], "up": True},
    "resistors": [
        {"from": "d15", "to": "f15"},
        {"from": "d17", "to": "f17"},
        {"from": "d18", "to": "f18"},
    ],
    "knob": {"legs": ["f22", "f24", "f26"]},
    "wires": [
        {"from": "c7", "to": "c15", "colour": "red", "clip": "none", "arch": -16},
        {"from": "b6", "to": "b17", "colour": "green", "clip": "none", "arch": -16},
        {"from": "a5", "to": "a18", "colour": "blue", "clip": "none", "arch": -16},
        {"from": "f16", "to": "bot-16", "colour": "black", "clip": "none"},
        {"from": "a12", "to": "bot-11", "colour": "black", "clip": "none"},
    ] + PLUG_POWER + PLUG_KNOB,
    "notes": [
        ("red", "From c7 (pin 13's line: P13) to c15. A resistor jumps the gap from d15 to f15, for the red leg (g15)."),
        ("green", "From b6 (pin 14's line: P14) to b17, and a resistor from d17 to f17, for the green leg (g17)."),
        ("blue", "From a5 (pin 15's line: P15) to a18, and a resistor from d18 to f18, for the blue leg (g18)."),
        ("black", "The LED's longest leg (g16) is −: a wire from f16, over the gap, to the bottom − line. A short"),
        (None, "one from a12 (GND's line, below the breakout) feeds that − line."),
    ] + PLUG_POWER_NOTES + PLUG_KNOB_NOTES + [
        ("warn", "Check your LED's legs: the longest is −. Ours go red, −, green, blue. Is yours different?"),
        PLUG_WARN,
    ],
    "shaded_note": True,
}
COLOUR_KNOB_PLUG_STEPS = steps(COLOUR_KNOB_PLUG, [], [
    ("the knob", [5, 6, 7, 8, 9], [PLUG_NOTE] + PLUG_POWER_NOTES + PLUG_KNOB_NOTES + [PLUG_WARN],
     ["rgb", "resistors"]),
    ("the colour-changing LED", [0, 1, 2, 3, 4], COLOUR_KNOB_PLUG["notes"][0:5] + [COLOUR_KNOB_PLUG["notes"][10]], []),
])

# The tiny screen: its pins are in row a, below the breakout's pins 19 and 20, and the knob is on the top half.
SCREEN_KNOB_PLUG = {
    "screen": ["Hello!"],
    "title": "The tiny screen, and a knob",
    "breadboard": True,
    "microbit": False,
    "plug": True,
    "oled": {"pins": ["a14", "a15", "a16", "a17"], "names": ["GND", "VCC", "SCL", "SDA"]},
    "knob": {"legs": ["f22", "f24", "f26"]},
    "wires": PLUG_POWER + [
        {"from": "top+15", "to": "e15", "colour": "red", "clip": "none"},
        {"from": "b12", "to": "b14", "colour": "black", "clip": "none", "arch": 10},
        {"from": "d3", "to": "d16", "colour": "yellow", "clip": "none", "arch": -16},
        {"from": "c2", "to": "c17", "colour": "blue", "clip": "none", "arch": -16},
    ] + [dict(PLUG_KNOB[0]), dict(PLUG_KNOB[1], colour="green"), dict(PLUG_KNOB[2])],
    "notes": PLUG_POWER_NOTES + [
        ("red", "The screen's four pins in a14 to a17. A long wire from the top + line, over the gap, to e15: VCC (power)."),
        ("black", "A short wire from b12 (GND's line, below the breakout) to b14, the screen's GND."),
        ("yellow", "From d3 (pin 19's line: P19) to d16, the screen's SCL (the clock)."),
        ("blue", "From c2 (pin 20's line: P20) to c17, the screen's SDA (the data)."),
        PLUG_KNOB_NOTES[0],
        ("green", PLUG_KNOB_NOTES[1][1]),
        PLUG_KNOB_NOTES[2],
        ("warn", "Read the labels on your screen: the pin order varies. GND and VCC swapped can break it."),
        PLUG_WARN,
    ],
    "shaded_note": True,
}
SCREEN_KNOB_PLUG_STEPS = steps(SCREEN_KNOB_PLUG, [], [
    ("the screen", [0, 1, 2, 3, 4, 5], [PLUG_NOTE] + SCREEN_KNOB_PLUG["notes"][0:6]
     + [SCREEN_KNOB_PLUG["notes"][9], PLUG_WARN], ["knob"]),
    ("the knob", [6, 7, 8], SCREEN_KNOB_PLUG["notes"][6:9], []),
])

# Week 4's breadboard stretch: spy on a remote control. Just the infrared receiver, on each of the two breadboards.
IR_WARN = ("warn", "Check the legs before the micro:bit has power: dome facing you, they go OUT, GND, VCC.")
IR_RECEIVER = {
    "title": "An infrared receiver, to spy on a remote control",
    "breadboard": True,
    "breakout": True,
    "module": {"pins": ["f10", "f11", "f12"], "names": ["OUT", "GND", "VCC"], "look": "ir",
               "label": "infrared receiver, its dome facing out"},
    "wires": [
        {"from": "P8", "to": "j10", "colour": "green", "clip": "none"},
        {"from": "0V", "to": "j11", "colour": "black", "clip": "none"},
        {"from": "3V", "to": "j12", "colour": "red", "clip": "none"},
    ],
    "notes": [
        ("green", "Pin 8 to j10, the receiver's OUT: it flickers as the remote's flashes arrive."),
        ("black", "0V (the breakout's name for GND) to j11, the receiver's GND."),
        ("red", "3V to j12, the receiver's VCC (power)."),
        IR_WARN,
    ],
    "shaded_note": True,
}
IR_RECEIVER_PLUG = {
    "title": "An infrared receiver, to spy on a remote control",
    "breadboard": True,
    "microbit": False,
    "plug": True,
    "module": {"pins": ["f16", "f17", "f18"], "names": ["OUT", "GND", "VCC"], "look": "ir",
               "label": "infrared receiver, its dome facing out"},
    "wires": [
        {"from": "i11", "to": "i16", "colour": "green", "clip": "none", "arch": 20},
        {"from": "h12", "to": "h17", "colour": "black", "clip": "none", "arch": 20},
        {"from": "j2", "to": "j18", "colour": "red", "clip": "none", "arch": 60},
    ],
    "notes": [
        PLUG_NOTE,
        ("green", "From i11 (pin 8's line: P8) to i16, the receiver's OUT: it flickers as the remote's flashes arrive."),
        ("black", "From h12 (GND's line) to h17, the receiver's GND."),
        ("red", "From j2 (3V's line of holes) to j18, the receiver's VCC (power)."),
        IR_WARN,
        PLUG_WARN,
    ],
    "shaded_note": True,
}


DIAGRAMS = {
    "xmas_microbit_power": (BLOCKS, XMAS_3V),
    "xmas_rainbow": (BLOCKS, XMAS_RAINBOW),
    "fruit_piano": (BLOCKS, FRUIT_PIANO),
    "door_sensor": (BLOCKS, DOOR_SENSOR),
    "strip_test": (BLOCKS, STRIP_TEST),
    "techno_bit_strip": (BLOCKS, TECHNO_BIT_STRIP),
    "techno_bit_speaker": (BLOCKS, TECHNO_BIT_SPEAKER),
    "breadboard_inside": (HACKERS, BREADBOARD_INSIDE),
    "one_led": (HACKERS, ONE_LED),
    "traffic_lights": (HACKERS, TRAFFIC_LIGHTS),
    "crossing": (HACKERS, CROSSING),
    "knob": (HACKERS, KNOB),
    "rgb_knob": (HACKERS, RGB_KNOB),
    "oled": (HACKERS, OLED),
    "strip_distance": (HACKERS, STRIP_DISTANCE),
    "controller": (HACKERS, CONTROLLER),
    "distance_oled": (HACKERS, DISTANCE_OLED),
    "distance_screen": (HACKERS, DISTANCE_SCREEN),
    "pir_oled": (HACKERS, PIR_OLED),
    "reed_oled": (HACKERS, REED_OLED),
    "alarm_oled": (HACKERS, ALARM_OLED),
    "ir_oled": (HACKERS, IR_OLED),
    "motion_sensor": (BLOCKS, MOTION_SENSOR),
    "colour_knob": (BLOCKS, RGB_KNOB),
    "screen_knob": (BLOCKS, SCREEN_KNOB),
    "ir_receiver": (BLOCKS, IR_RECEIVER),
}
for _name, _steps in (("controller", CONTROLLER_STEPS), ("ir_oled", IR_STEPS), 
                      ("alarm_oled", ALARM_STEPS)):
    for _n, _c in enumerate(_steps, 1):
        DIAGRAMS[f"{_name}_step{_n}"] = (HACKERS, _c)
for _name, _steps in (("colour_knob", COLOUR_KNOB_STEPS), ("screen_knob", SCREEN_KNOB_STEPS)):
    for _n, _c in enumerate(_steps, 1):
        DIAGRAMS[f"{_name}_step{_n}"] = (BLOCKS, _c)

MICROBIT_DIR = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------------------------------------------------------
# Drawing. You shouldn't need to change anything below to change a circuit.
# ---------------------------------------------------------------------------------------------------------------

P = 24                      # breadboard hole spacing (0.1 inch) in picture units
WIDTH = 900

# The micro:bit, front view, edge connector at the bottom.
MB_W, MB_H = 460, 300
MB_X = WIDTH / 2 - MB_W / 2
MB_Y = 70
MB_BOTTOM = MB_Y + MB_H
BIG_PINS = ["0", "1", "2", "3V", "GND"]
PIN_X = {name: WIDTH / 2 + (i - 2) * 92 for i, name in enumerate(BIG_PINS)}
PIN_Y = MB_BOTTOM - 22      # the hole in each big pin, where a clip bites

BB_X, BB_Y = 72, 540        # breadboard's top-left corner
COLS = 30
BB_W = 30 + (COLS - 1) * P + 30

ROW_Y = {}
_y = BB_Y + 22
ROW_Y["top-"], ROW_Y["top+"] = _y, _y + P
_y += P + 46
for _r in "jihgf":
    ROW_Y[_r] = _y
    _y += P
_y += P                     # the middle gap
for _r in "edcba":
    ROW_Y[_r] = _y
    _y += P
_y += 46 - P
ROW_Y["bot-"], ROW_Y["bot+"] = _y, _y + P
BB_H = ROW_Y["bot+"] + 22 - BB_Y

# The Kitronik breakout's pins, left to right, as printed on the board (the 5609 has the v1.2 breakout).
# None = a gap. Pins 19 and 20 have no header fitted on the 5609.
HEADER = ["3", "0", "4", "5", "6", "7", "1", "8", "9", "10", "11", "12", "2", "13", "14", "15", "16",
          "3V", "0V", "0V", None, None, "19", "20"]
HDR_X0 = BB_X + BB_W / 2 - (len(HEADER) - 1) * P / 2
HDR_Y = BB_Y - 120

COLOURS = {
    "purple": "#7b4fc9", "white": "#f4f4f4", "grey": "#a9a9a9", "black": "#222222", "red": "#d93030",
    "green": "#2f9e44", "blue": "#2f6fd9", "yellow": "#f2c600", "orange": "#f08c00", "amber": "#f59f00",
}
COLOURS["infrared"] = "#cfe3f2"        # an infrared LED: clear, or a pale blue
LED_DARK = {"red": "#8a1010", "amber": "#a86400", "green": "#1d6b2c", "infrared": "#6f8fa8"}

# A resistor: 220 Ω (red red brown gold) is what the starter packs have most of. 10 kΩ is brown black orange gold.
BANDS = ["#d02020", "#d02020", "#7a4a21", "#c9a227"]
BANDS_BY_VALUE = {"220": BANDS, "10k": ["#7a4a21", "#222222", "#f08c00", "#c9a227"]}

STRIP_PITCH = 62            # between lights on the strip
STRIP_PADS = [("5V", "STRIP_5V"), ("DIN", "STRIP_DIN"), ("GND", "STRIP_GND")]   # along the top edge, from the end
PAD_GAP = 80
RAINBOW_STEP = 30           # an animated strip: degrees of hue per frame (two frames move a colour one light along)
CABLE_UP = 330              # how far above the strip the cable's pins stand


def col_x(col):
    return BB_X + 30 + (col - 1) * P


def has_rail_hole(col):
    return col % 6 != 0


def where(spot, circuit):
    """Turn a spot ("j12", "top-5", "GND", "LED0+", "STRIP_DIN", (x, y)...) into (x, y)."""
    if isinstance(spot, tuple):
        return spot
    hdr = spot[1:] if spot.startswith("P") and spot[1:].isdigit() else spot
    if circuit.get("breakout") and hdr == "0V2":
        return HDR_X0 + HEADER.index("0V", HEADER.index("0V") + 1) * P, HDR_Y     # the second 0V pin
    if circuit.get("breakout") and hdr in HEADER:
        return HDR_X0 + HEADER.index(hdr) * P, HDR_Y     # with a breakout, "3V" means its header pin
    if spot in PIN_X:
        return PIN_X[spot], PIN_Y
    if hdr in HEADER:
        return HDR_X0 + HEADER.index(hdr) * P, HDR_Y
    if spot[:4] in ("top-", "top+", "bot-", "bot+"):
        col = int(spot[4:])
        if not has_rail_hole(col):
            sys.exit(f"{spot}: there's no rail hole under column {col}")
        return col_x(col), ROW_Y[spot[:4]]
    if spot[0] in "abcdefghij" and spot[1:].isdigit():
        return col_x(int(spot[1:])), ROW_Y[spot[0]]
    if spot.startswith("LED"):
        led = circuit["free_leds"][int(spot[3])]
        x, y = led["at"]
        if spot.endswith("+"):
            return x - 10, y + 120         # the bottom of the long leg
        return x + 10, y + 190             # the far end of the resistor
    if spot.startswith("STRIP_"):
        st = circuit["strip"]
        for k, (_, key) in enumerate(STRIP_PADS):
            if key == spot:
                return st["x"] + 40 + k * PAD_GAP, st["y"] - 50
    if spot.startswith("CABLE_"):
        st = circuit["strip"]
        return PIN_X[st["cable"][spot][2]], st["y"] - CABLE_UP      # the tip of the wire's pin
    if spot.startswith("AUX_"):
        ax, ay = circuit["aux"]["x"], circuit["aux"]["y"]
        return (ax + 22, ay - 14) if spot == "AUX_TIP" else (ax + 170, ay - 16)
    if spot.startswith("DOOR"):
        dr = circuit["door"]
        return PIN_X[dr["pins"][int(spot[4:])]], dr["y"] - DOOR_TIP_UP
    if spot.startswith("FRUIT"):
        fr = circuit["fruits"][int(spot[5:])]
        return (fr["x"], fr["y"] - 52) if fr["kind"] == "orange" else (fr["x"] - 58, fr["y"] - 34)
    sys.exit(f"{spot}: don't know where that is")


def label(x, y, text, cls="label", anchor="middle"):
    """Text on a pale patch, so it reads clearly over the breadboard's holes."""
    w = len(text) * 7.3 + 10
    left = {"middle": x - w / 2, "start": x - 4, "end": x - w + 4}[anchor]
    extra = {"middle": "", "start": " left", "end": " end"}[anchor]
    return (f'<rect x="{left}" y="{y - 14}" width="{w}" height="19" rx="4" fill="#fff" opacity="0.9"/>'
            f'<text x="{x}" y="{y}" class="{cls}{extra}">{text}</text>')


def svg_microbit(out, circuit):
    x, y, w, h = MB_X, MB_Y, MB_W, MB_H
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#1b1b1b"/>')
    out.append(f'<polygon points="{x},{y + 14} {x + 14},{y} {x + 70},{y} {x},{y + 70}" fill="#2bb5a0"/>')
    out.append(f'<polygon points="{x + 80},{y} {x + 120},{y} {x + 80},{y + 40}" fill="#2bb5a0"/>')
    cx = x + w / 2
    out.append(f'<rect x="{cx - 26}" y="{y + 18}" width="52" height="26" rx="13" fill="none" '
               f'stroke="#c8a24a" stroke-width="4"/>')
    for r in range(5):
        for c in range(5):
            out.append(f'<rect x="{cx - 64 + c * 32 - 3}" y="{y + 62 + r * 28 - 6}" width="6" height="12" '
                       f'fill="#3a3a3a"/>')   # unlit, as in the idea pictures
    for bx, name in ((x + 55, "A"), (x + w - 55, "B")):
        out.append(f'<rect x="{bx - 18}" y="{y + 100}" width="36" height="36" fill="#999"/>')
        out.append(f'<circle cx="{bx}" cy="{y + 118}" r="11" fill="#222"/>')
        out.append(f'<text x="{bx}" y="{y + 162}" class="mb">{name}</text>')
    # the edge connector: small gold teeth, with the five big pins on top
    out.append(f'<rect x="{x + 8}" y="{MB_BOTTOM - 48}" width="{w - 16}" height="44" fill="#1b1b1b"/>')
    for k in range(int((w - 30) / 9)):
        tx = x + 15 + k * 9
        out.append(f'<rect x="{tx}" y="{MB_BOTTOM - 16}" width="5" height="16" fill="#c9a227"/>')
    used = {spot for wire in circuit["wires"] for spot in (wire["from"], wire["to"]) if spot in PIN_X}
    for name in BIG_PINS:
        px = PIN_X[name]
        out.append(f'<rect x="{px - 30}" y="{MB_BOTTOM - 48}" width="60" height="48" rx="4" fill="#d9ac3a" '
                   f'stroke="#9c7a1e"/>')
        out.append(f'<circle cx="{px}" cy="{PIN_Y}" r="9" fill="#1b1b1b"/>')
        out.append(f'<rect x="{px - 24}" y="{MB_BOTTOM - 76}" width="48" height="22" rx="4" fill="#1b1b1b"/>')
        out.append(f'<text x="{px}" y="{MB_BOTTOM - 59}" class="pin{" on" if name in used else ""}">{name}</text>')
    out.append(f'<text x="{x + w - 12}" y="{y + 26}" class="small end">micro:bit</text>')
    out.append(f'<text x="{x + 12}" y="{y + h - 112}" class="small left">power: USB cable</text>')
    out.append(f'<text x="{x + 12}" y="{y + h - 96}" class="small left">or battery pack</text>')


def svg_microbit_plugged(out):
    """The micro:bit plugged into the breakout's slot, so its pins are hidden."""
    w, h = 420, 250
    x = BB_X + BB_W / 2 - w / 2
    y = HDR_Y - 70 - h
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h + 20}" rx="14" fill="#1b1b1b"/>')
    out.append(f'<polygon points="{x},{y + 14} {x + 14},{y} {x + 70},{y} {x},{y + 70}" fill="#2bb5a0"/>')
    out.append(f'<polygon points="{x + 80},{y} {x + 120},{y} {x + 80},{y + 40}" fill="#2bb5a0"/>')
    cx = x + w / 2
    out.append(f'<rect x="{cx - 26}" y="{y + 22}" width="52" height="26" rx="13" fill="none" '
               f'stroke="#c8a24a" stroke-width="4"/>')
    for r in range(5):
        for c in range(5):
            out.append(f'<rect x="{cx - 64 + c * 32 - 3}" y="{y + 70 + r * 30 - 6}" width="6" height="12" '
                       f'fill="#3a3a3a"/>')   # unlit, as in the idea pictures
    for bx, name in ((x + 50, "A"), (x + w - 50, "B")):
        out.append(f'<rect x="{bx - 18}" y="{y + 115}" width="36" height="36" fill="#999"/>')
        out.append(f'<circle cx="{bx}" cy="{y + 133}" r="11" fill="#222"/>')
        out.append(f'<text x="{bx}" y="{y + 180}" class="mb">{name}</text>')
    out.append(f'<text x="{cx}" y="{y + h + 2}" class="mb small2">micro:bit, plugged in</text>')


def svg_breakout(out, circuit):
    x0 = HDR_X0 - 40
    x1 = HDR_X0 + (len(HEADER) - 1) * P + 40
    y0 = HDR_Y - 70
    out.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="140" rx="6" fill="#151515"/>')
    out.append(f'<rect x="{x0 + 30}" y="{y0 + 2}" width="{x1 - x0 - 60}" height="30" fill="#000"/>')
    for i, name in enumerate(HEADER):
        if name is None or (name in ("19", "20") and not circuit.get("headers_19_20")):
            continue
        hx = HDR_X0 + i * P
        out.append(f'<rect x="{hx - 7}" y="{HDR_Y - 7}" width="14" height="14" fill="#555"/>')
        out.append(f'<circle cx="{hx}" cy="{HDR_Y}" r="3.5" fill="#bbb"/>')
    # the board's name, in the corner the wires don't pass through
    tx, cls = (x0 + 12, "pin2 left") if circuit.get("headers_19_20") else (x1 - 12, "pin2 end")
    if circuit.get("breakout_name_x"):
        tx, cls = circuit["breakout_name_x"], "pin2"
    # one line, low on the board, clear of the pin numbers above it
    out.append(f'<text x="{tx}" y="{y0 + 128}" class="{cls}">Kitronik breakout (5609)</text>')


def svg_pin_labels(out, circuit):
    """The breakout's pin names, drawn over the wires so none is hidden. Pins in use are picked out."""
    used = {where(w[k], circuit)[0] for w in circuit["wires"] for k in ("from", "to")
            if where(w[k], circuit)[1] == HDR_Y}
    for i, name in enumerate(HEADER):
        if name is None or (name in ("19", "20") and not circuit.get("headers_19_20")):
            continue
        hx = HDR_X0 + i * P
        out.append(f'<rect x="{hx - 11}" y="{HDR_Y + 18}" width="22" height="16" rx="3" fill="#151515"/>')
        out.append(f'<text x="{hx}" y="{HDR_Y + 30}" class="pin2{" on" if hx in used else ""}">{name}</text>')


def svg_plug(out, circuit):
    """Kitronik's breadboard breakout (5664), from above: a green board across the middle gap, a pin in rows f
    and e of each of its columns, and the slot the micro:bit stands in."""
    x0, x1 = col_x(PLUG_COL) - 14, col_x(PLUG_COL + len(PLUG_TOP) - 1) + 14
    y0, y1 = ROW_Y["f"] - 11, ROW_Y["e"] + 11
    out.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="4" fill="#1e8a44" '
               f'stroke="#12602d" stroke-width="2"/>')
    mid = (ROW_Y["f"] + ROW_Y["e"]) / 2
    out.append(f'<rect x="{x0 + 8}" y="{mid - 3}" width="{x1 - x0 - 16}" height="6" rx="2" fill="#111"/>')
    for i in range(len(PLUG_TOP)):
        for row in "fe":
            x, y = col_x(PLUG_COL + i), ROW_Y[row]
            out.append(f'<rect x="{x - 5}" y="{y - 5}" width="10" height="10" fill="#c9a227"/>')
    out.append(label(x0, ROW_Y["top-"] - 30, "breakout (Kitronik 5664): the micro:bit stands in its slot", anchor="start"))


def svg_plug_labels(out, circuit):
    """The breakout's pin names, drawn over the wires. A pin is picked out when a wire is in its line of holes."""
    cols = {"top": set(), "bottom": set()}
    for w in circuit["wires"]:
        for k in ("from", "to"):
            s = w[k]
            if isinstance(s, str) and s[0] in "abcdefghij" and s[1:].isdigit():
                cols["top" if s[0] in "fghij" else "bottom"].add(int(s[1:]))
    mid = (ROW_Y["f"] + ROW_Y["e"]) / 2
    for names, half, y in ((PLUG_TOP, "top", mid - 7), (PLUG_BOTTOM, "bottom", mid + 15)):
        for i, name in enumerate(names):
            on = " on" if PLUG_COL + i in cols[half] else ""
            out.append(f'<text x="{col_x(PLUG_COL + i)}" y="{y}" class="plug{on}">{name}</text>')


def svg_breadboard(out, circuit):
    out.append(f'<rect x="{BB_X}" y="{BB_Y}" width="{BB_W}" height="{BB_H}" rx="8" fill="#f2f2ef" '
               f'stroke="#cfcfcf"/>')
    gy = ROW_Y["f"] + P / 2
    out.append(f'<rect x="{BB_X}" y="{gy}" width="{BB_W}" height="{P}" fill="#dcdcd8"/>')
    for rail in ("top", "bot"):
        ym, yp = ROW_Y[rail + "-"], ROW_Y[rail + "+"]
        out.append(f'<line x1="{BB_X + 20}" x2="{BB_X + BB_W - 20}" y1="{ym - 14}" y2="{ym - 14}" '
                   f'stroke="#3b6fd6" stroke-width="2"/>')
        out.append(f'<line x1="{BB_X + 20}" x2="{BB_X + BB_W - 20}" y1="{yp + 14}" y2="{yp + 14}" '
                   f'stroke="#d63b3b" stroke-width="2"/>')
        for xx in (BB_X + 12, BB_X + BB_W - 12):
            out.append(f'<text x="{xx}" y="{ym + 5}" class="rail" fill="#3b6fd6">−</text>')
            out.append(f'<text x="{xx}" y="{yp + 6}" class="rail" fill="#d63b3b">+</text>')
    # the holes in use, and the strips of five they're in: shaded, because they're joined inside
    spots = list(circuit["rgb"]["legs"]) if circuit.get("rgb") else []
    for l in circuit.get("leds", []):
        spots += [l["anode"], l["cathode"]]
    for r in circuit.get("resistors", []):
        spots += [r["from"], r["to"]]
    for w in circuit["wires"]:
        spots += [w["from"], w["to"]]
    if circuit.get("oled"):
        spots += circuit["oled"]["pins"]
    for part in ("button", "knob", "reed"):
        if circuit.get(part):
            spots += circuit[part]["legs"]
    for b in circuit.get("buttons", []):
        spots += b["legs"]
    for m in modules(circuit):
        spots += m["pins"]
    used = {s for s in spots if isinstance(s, str)}
    strips = set()
    for s in used:
        if s[0] in "abcdefghij" and s[1:].isdigit():
            strips.add(("top" if s[0] in "fghij" else "bottom", int(s[1:])))
    if circuit.get("demo"):
        strips |= {("top", 4), ("bottom", 4)}
        for rail, fill in (("top-", "#cfe0ff"), ("top+", "#ffd6d6"), ("bot-", "#cfe0ff"), ("bot+", "#ffd6d6")):
            out.append(f'<rect x="{BB_X + 24}" y="{ROW_Y[rail] - 9}" width="{BB_W - 48}" height="18" rx="9" '
                       f'fill="{fill}"/>')
    for half, col in sorted(strips):
        rows = "jf" if half == "top" else "ea"
        y0, y1 = ROW_Y[rows[0]], ROW_Y[rows[1]]
        out.append(f'<rect x="{col_x(col) - 9}" y="{y0 - 9}" width="18" height="{y1 - y0 + 18}" rx="9" '
                   f'fill="#cdeccf"/>')
    for col in range(1, COLS + 1):
        x = col_x(col)
        for r in "jihgfedcba":
            out.append(hole(x, ROW_Y[r], f"{r}{col}" in used))
        if has_rail_hole(col):
            for rail in ("top-", "top+", "bot-", "bot+"):
                out.append(hole(x, ROW_Y[rail], f"{rail}{col}" in used))
        if col == 1 or col % 5 == 0:
            out.append(f'<text x="{x}" y="{ROW_Y["j"] - 16}" class="num">{col}</text>')
            out.append(f'<text x="{x}" y="{ROW_Y["a"] + 24}" class="num">{col}</text>')
    for r in "jihgfedcba":
        out.append(f'<text x="{BB_X + 14}" y="{ROW_Y[r] + 4}" class="num">{r}</text>')
        out.append(f'<text x="{BB_X + BB_W - 14}" y="{ROW_Y[r] + 4}" class="num">{r}</text>')
    if circuit.get("demo"):
        out.append(label(col_x(16), ROW_Y["top-"] + 5, "− line: every hole joined, all the way along"))
        out.append(label(col_x(16), ROW_Y["top+"] + 5, "+ line: joined all the way along too"))
        out.append(label(col_x(5) + 6, ROW_Y["h"] + 5, "f4 to j4: these five holes are joined", anchor="start"))
        out.append(label(col_x(5) + 6, ROW_Y["c"] + 5, "a4 to e4: joined to each other, not to f4–j4", anchor="start"))
        out.append(label(col_x(22), ROW_Y["f"] + P + 5, "the gap: the two halves aren't joined"))
        hx, hy = col_x(18), ROW_Y["d"]
        out.append(f'<circle cx="{hx}" cy="{hy}" r="10" fill="none" stroke="#d93030" stroke-width="3"/>')
        out.append(label(hx + 18, hy + 5, "this hole is d18", anchor="start"))


def hole(x, y, in_use):
    if in_use:
        return f'<rect x="{x - 4}" y="{y - 4}" width="8" height="8" fill="#333" stroke="#2f9e44" stroke-width="2"/>'
    return f'<rect x="{x - 3.5}" y="{y - 3.5}" width="7" height="7" fill="#6a6a6a"/>'


def resistor(out, x0, y0, x1, y1, text="resistor", text_side=1, bands=BANDS):
    """A resistor between two points, at any angle, with its leads."""
    out.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="#9a9a9a" stroke-width="3"/>')
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    length = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    bw = min(length * 0.6, 56)
    import math
    angle = math.degrees(math.atan2(y1 - y0, x1 - x0))
    out.append(f'<g transform="rotate({angle:.1f} {mx} {my})">')
    out.append(f'<rect x="{mx - bw / 2}" y="{my - 8}" width="{bw}" height="16" rx="7" fill="#e6d3a3" '
               f'stroke="#a8956a"/>')
    for i, band in enumerate(bands):
        bx = mx - bw / 2 + bw * (0.18 + 0.64 * i / (len(bands) - 1))
        out.append(f'<rect x="{bx - 2.5}" y="{my - 8}" width="5" height="16" fill="{band}"/>')
    out.append('</g>')
    if text:
        if abs(x1 - x0) < abs(y1 - y0):         # upright: label beside it
            out.append(label(mx + text_side * 16, my + 5, text, anchor="start" if text_side > 0 else "end"))
        else:
            out.append(label(mx, my - 16, text))


def led_body(out, mx, cy, colour, side=1):
    """The LED's coloured dome, seen from above, with the rim's flat edge on the short (-) leg's side."""
    fill = COLOURS[colour]
    dark = LED_DARK.get(colour, "#555")
    r, d = 17, 12
    h = (r * r - d * d) ** 0.5
    fx = mx + side * d
    sweep = 0 if side > 0 else 1
    out.append(f'<path d="M{fx},{cy - h} A{r},{r} 0 1 {sweep} {fx},{cy + h} Z" fill="{fill}" '
               f'stroke="{dark}" stroke-width="2"/>')
    out.append(f'<line x1="{fx}" y1="{cy - h}" x2="{fx}" y2="{cy + h}" stroke="{dark}" stroke-width="3"/>')
    out.append(f'<circle cx="{mx - side * 2}" cy="{cy}" r="11" fill="{fill}" stroke="{dark}" stroke-width="1"/>')
    out.append(f'<circle cx="{mx - side * 6}" cy="{cy - 5}" r="3.5" fill="#fff" opacity="0.6"/>')


def svg_leds(out, circuit):
    """LEDs on the breadboard: legs in two holes, the body hanging just below them."""
    for l in circuit.get("leds", []):
        (ax, ay), (kx, ky) = where(l["anode"], circuit), where(l["cathode"], circuit)
        mx = (ax + kx) / 2
        by = ay + P * 1.25
        cy = by + 6
        side = 1 if kx > ax else -1
        out.append(f'<path d="M{ax},{ay} L{ax},{ay + 8} L{ax - side * 5},{ay + 13} L{ax},{ay + 18} L{ax},{by}" '
                   f'fill="none" stroke="#9a9a9a" stroke-width="3"/>')
        out.append(f'<line x1="{kx}" y1="{ky}" x2="{kx}" y2="{by}" stroke="#9a9a9a" stroke-width="3"/>')
        led_body(out, mx, cy, l["colour"], side)
        out.append(label(mx, cy + 40, l.get("text", f'{l["label"]} LED')))


OLED_SIZE = 256             # the screen's board, about 27 mm square


def svg_oled(out, circuit):
    """A 0.96" OLED screen module: its row of pins in the breadboard, the board lying over the holes below."""
    o = circuit.get("oled")
    if not o:
        return
    xs = [where(p, circuit)[0] for p in o["pins"]]
    py = where(o["pins"][0], circuit)[1]
    cx = (xs[0] + xs[-1]) / 2
    x0, y0 = cx - OLED_SIZE / 2, py - 16
    out.append(f'<rect x="{x0}" y="{y0}" width="{OLED_SIZE}" height="{OLED_SIZE}" rx="8" fill="#1f4f9a" '
               f'stroke="#163a72" stroke-width="2"/>')
    for hx in (x0 + 14, x0 + OLED_SIZE - 14):
        for hy in (y0 + 14, y0 + OLED_SIZE - 14):
            out.append(f'<circle cx="{hx}" cy="{hy}" r="7" fill="#f2f2ef" stroke="#163a72"/>')
    sx, sy = x0 + 14, y0 + 64
    out.append(f'<rect x="{sx}" y="{sy}" width="{OLED_SIZE - 28}" height="{OLED_SIZE - 110}" fill="#0b0b0b"/>')
    screen = circuit.get("screen", ["Hello!"])
    if screen == "sketch":
        # Week 2's Etch-a-Sketch: a line drawn with the controller's buttons.
        pts = [(20, 110), (20, 40), (90, 40), (90, 80), (150, 80), (150, 30), (205, 30)]
        path = " ".join(f"{sx + x},{sy + y}" for x, y in pts)
        out.append(f'<polyline points="{path}" fill="none" stroke="#8fd3ff" stroke-width="5"/>')
    else:
        for i, line in enumerate(screen):
            out.append(f'<text x="{sx + 14}" y="{sy + 34 + i * 28}" class="oled left">{line}</text>')
    for x, name in zip(xs, o["names"]):
        out.append(f'<rect x="{x - 4}" y="{py - 4}" width="8" height="8" fill="#c9a227"/>')
        out.append(f'<text x="{x}" y="{py + 30}" class="oledpin">{name}</text>')
    out.append(label(cx, y0 + OLED_SIZE + 22, "OLED screen, 128 × 64 (I2C)"))


def svg_button(out, circuit):
    """A tall tactile switch across the middle gap, seen from above: a square body with a round cap."""
    for b in ([circuit["button"]] if circuit.get("button") else []) + circuit.get("buttons", []):
        one_button(out, circuit, b)


def one_button(out, circuit, b):
    pts = [where(l, circuit) for l in b["legs"]]
    xs, ys = [x for x, _ in pts], [y for _, y in pts]
    for x, y in pts:
        out.append(f'<rect x="{x - 4}" y="{y - 4}" width="8" height="8" fill="#9a9a9a"/>')
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    half = (max(ys) - min(ys)) / 2 - 2
    out.append(f'<rect x="{cx - half}" y="{cy - half}" width="{2 * half}" height="{2 * half}" rx="3" '
               f'fill="#3a3a3a" stroke="#111" stroke-width="2"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{half * 0.55}" fill="#222" stroke="#666" stroke-width="2"/>')
    if b.get("label"):
        out.append(label(cx, cy + half + 22, b["label"]))     # under it, so buttons side by side have room
    else:
        out.append(label(max(xs) + 22, cy + 5, "button", anchor="start"))


def svg_knob(out, circuit):
    """A potentiometer: three legs in a row, the body and its turning knob over the holes below them."""
    k = circuit.get("knob")
    if not k:
        return
    pts = [where(l, circuit) for l in k["legs"]]
    xs = [x for x, _ in pts]
    py = pts[0][1]
    cx = (xs[0] + xs[-1]) / 2
    w = xs[-1] - xs[0] + 40
    top = py + 10
    for x, _ in pts:
        out.append(f'<line x1="{x}" y1="{py}" x2="{x}" y2="{top + 6}" stroke="#9a9a9a" stroke-width="3"/>')
        out.append(f'<rect x="{x - 4}" y="{py - 4}" width="8" height="8" fill="#9a9a9a"/>')
    out.append(f'<rect x="{cx - w / 2}" y="{top}" width="{w}" height="{w}" rx="6" fill="#2f6fd9" '
               f'stroke="#1d4a99" stroke-width="2"/>')
    r = w * 0.36
    ky = top + w / 2
    out.append(f'<circle cx="{cx}" cy="{ky}" r="{r}" fill="#e9e9e9" stroke="#777" stroke-width="2"/>')
    out.append(f'<line x1="{cx}" y1="{ky}" x2="{cx}" y2="{ky - r + 4}" stroke="#333" stroke-width="4" '
               f'stroke-linecap="round"/>')
    out.append(label(cx + w / 2 + 12, ky + 5, "knob (potentiometer)", anchor="start"))


def svg_rgb(out, circuit):
    """An RGB LED from above: four legs in a row, and a cloudy white dome with red, green and blue overlapping
    inside it, because that's what it does: mixes the three."""
    rg = circuit.get("rgb")
    if not rg:
        return
    pts = [where(l, circuit) for l in rg["legs"]]
    xs = [x for x, _ in pts]
    py = pts[0][1]
    up = -1 if rg.get("up") else 1          # up: the dome is drawn above its legs, not below
    cx, cy, r = (xs[0] + xs[-1]) / 2, py + up * 44, 26
    for x, _ in pts:
        out.append(f'<line x1="{x}" y1="{py}" x2="{cx + (x - cx) * 0.5}" y2="{cy - up * (r - 6)}" stroke="#9a9a9a" '
                   f'stroke-width="3"/>')
        out.append(f'<rect x="{x - 4}" y="{py - 4}" width="8" height="8" fill="#9a9a9a"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f7f7f7" stroke="#999" stroke-width="2"/>')
    for colour, (dx, dy) in (("red", (-7, -5)), ("green", (7, -5)), ("blue", (0, 7))):
        out.append(f'<circle cx="{cx + dx}" cy="{cy + dy}" r="10" fill="{COLOURS[colour]}" opacity="0.45"/>')
    for x, name in zip(xs, ("R", "−", "G", "B")):
        out.append(f'<text x="{x}" y="{py - 10 if up > 0 else py + 17}" class="tiny2">{name}</text>')
    if up > 0:
        out.append(label(xs[0] - 22, cy + 5, "RGB LED", anchor="end"))
    else:
        out.append(label(xs[-1] + 22, cy + 5, "RGB LED", anchor="start"))


# Sensor modules that stand up in a row of holes, seen from the front. "sonar" is the ultrasonic distance sensor.
MODULE_LOOKS = {
    "sonar": {"w": 300, "h": 130, "fill": "#1f4f9a", "stroke": "#163a72",
              "label": "distance sensor (ultrasonic), standing up, facing out"},
    "pir": {"w": 120, "h": 130, "fill": "#2f7d3a", "stroke": "#1d5426"},
    "rfid": {"w": 378, "h": 190, "fill": "#1f5fb0", "stroke": "#163f78"},   # 40 mm wide, like the Joy-it board
    "ir": {"w": 76, "h": 84, "fill": "#1e1e1e", "stroke": "#000"},
}


def modules(circuit):
    """The circuit's standing-up modules, each with its look's sizes and colours filled in."""
    found = []
    if circuit.get("sonar"):
        found.append(dict(MODULE_LOOKS["sonar"], look="sonar", **circuit["sonar"]))
    for m in ([circuit["module"]] if circuit.get("module") else []) + circuit.get("modules", []):
        found.append(dict(MODULE_LOOKS[m["look"]], **m))
    return found


def module_bottom(m, circuit):
    return where(m["pins"][0], circuit)[1] + 14 + m["h"] + 40


def svg_modules(out, circuit):
    """Sensor modules standing in the breadboard, seen from the front: the board, its pins in a row along the top,
    and what's on its face (the sonar's two 'eyes', the PIR's white dome...)."""
    for m in modules(circuit):
        xs = [where(p, circuit)[0] for p in m["pins"]]
        py = where(m["pins"][0], circuit)[1]
        cx = (xs[0] + xs[-1]) / 2
        w, h = m["w"], m["h"]
        x0, y0 = cx - w / 2, py + 14
        for x in xs:
            out.append(f'<line x1="{x}" y1="{py}" x2="{x}" y2="{y0 + 4}" stroke="#9a9a9a" stroke-width="3"/>')
            out.append(f'<rect x="{x - 4}" y="{py - 4}" width="8" height="8" fill="#c9a227"/>')
        out.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="6" fill="{m["fill"]}" '
                   f'stroke="{m["stroke"]}" stroke-width="2"/>')
        look = m["look"]
        if look == "sonar":
            for ex in (x0 + 70, x0 + w - 70):
                out.append(f'<circle cx="{ex}" cy="{y0 + h / 2 + 8}" r="46" fill="#c8c8c8" stroke="#888" '
                           f'stroke-width="3"/>')
                out.append(f'<circle cx="{ex}" cy="{y0 + h / 2 + 8}" r="34" fill="#3a3a3a"/>')
        elif look == "pir":
            dy = y0 + 64
            out.append(f'<circle cx="{cx}" cy="{dy}" r="36" fill="#f7f7f7" stroke="#bbb" stroke-width="2"/>')
            for r in (24, 12):
                out.append(f'<circle cx="{cx}" cy="{dy}" r="{r}" fill="none" stroke="#d6d6d6" stroke-width="2"/>')
            out.append(f'<circle cx="{cx - 12}" cy="{dy - 14}" r="6" fill="#fff"/>')
        elif look == "ir":          # the infrared receiver's black body, and the dome that faces out
            out.append(f'<circle cx="{cx}" cy="{y0 + 50}" r="20" fill="#3a3a3a" stroke="#555" stroke-width="2"/>')
            out.append(f'<circle cx="{cx - 7}" cy="{y0 + 43}" r="5" fill="#777" opacity="0.7"/>')
        elif look == "rfid":
            out.append(f'<rect x="{x0 + 24}" y="{y0 + 28}" width="{w - 48}" height="{h - 66}" rx="14" fill="none" '
                       f'stroke="#d9ac3a" stroke-width="4"/>')
            out.append(f'<rect x="{x0 + 36}" y="{y0 + 40}" width="{w - 72}" height="{h - 90}" rx="10" fill="none" '
                       f'stroke="#d9ac3a" stroke-width="4"/>')
            out.append(f'<rect x="{cx - 16}" y="{y0 + h / 2 - 22}" width="32" height="32" fill="#222"/>')
        for x, name in zip(xs, m["names"]):
            small = ' style="font-size: 7.5px"' if look != "sonar" and len(name) > 3 else ""    # fits 0.1" apart
            out.append(f'<text x="{x}" y="{y0 + 16}" class="oledpin"{small}>{name}</text>')
        if m.get("name"):
            out.append(f'<text x="{cx}" y="{y0 + h - 10}" class="mb">{m["name"]}</text>')
        out.append(label(cx, y0 + h + 22, m["label"]))


REED_END_X = 862                # where the jumper wires' free ends sit, just right of the breadboard
REED_LANES = (668, 692)         # the heights they run at: between rows i and h, and between h and g (clear of the screen)
REED_SENSOR_X, REED_SENSOR_Y = 960, 880    # the door sensor block's top-left corner, right of the breadboard


def svg_reed(out, circuit):
    """The door sensor (an MC-38 magnetic contact switch, like a real burglar alarm's): a sealed white plastic block
    with the switch inside, and its magnet in a second plastic block of its own. Its two leads end in bare stranded
    wire, which won't stay in a breadboard, so each one reaches the breadboard through a crocodile lead and a
    male-to-male jumper wire: the jumper pushed into the hole ("legs"), one clip biting the jumper's free end and the
    other clip the sensor's bare lead. Drawn off the breadboard, on its right (the circuit's "width" makes room):
    each jumper runs from its hole to its free end just past the breadboard, a crocodile lead (green, yellow: not
    red and black, as either way round works) runs from there to the sensor's lead, and the magnet sits against
    the sensor ("open": True moves it away, for a screen that says the door's open). "glow": True makes the jumpers
    and leads glow, as a step's new wires."""
    rd = circuit.get("reed")
    if not rd:
        return
    clips = rd.get("clips", ["green", "yellow"])
    sx, sy = REED_SENSOR_X, REED_SENSOR_Y
    lead_x = (sx + 100, sx + 40)     # where each sensor lead's bare end is, crossing-free
    for k, hole_at in enumerate(rd["legs"]):
        hx, hy = where(hole_at, circuit)
        # which lane, so the two jumpers don't cross: from holes above the lanes (row i), the right-hand one runs
        # higher; from holes below them (row f), the left-hand one
        lane = k if hy > REED_LANES[1] else 1 - k
        ey = REED_LANES[lane]
        jumper = f"M{hx},{hy} C{hx + 50},{ey} {REED_END_X - 90},{ey} {REED_END_X - 22},{ey}"
        bx, by = lead_x[lane], sy - 64                 # the bare end of the sensor's lead, where the second clip bites
        ax = REED_END_X + 10                        # where the first clip bites the jumper's pin
        lead = f"M{ax + 34},{ey} C{ax + 100},{ey} {bx},{by - 100} {bx},{by - 34}"
        if rd.get("glow"):
            for d in (jumper, lead):
                out.append(f'<path d="{d}" fill="none" stroke="#ffd43b" stroke-width="22" stroke-linecap="round" '
                           f'opacity="0.75"/>')
        # the jumper wire: its plastic end in the hole, its free end's plastic and metal pin past the breadboard
        out.append(f'<path d="{jumper}" fill="none" stroke="#333" stroke-width="9" stroke-linecap="round"/>')
        out.append(f'<path d="{jumper}" fill="none" stroke="{COLOURS["grey"]}" stroke-width="6" '
                   f'stroke-linecap="round"/>')
        out.append(f'<rect x="{hx - 6}" y="{hy - 6}" width="12" height="12" rx="2" fill="#222"/>')
        out.append(f'<rect x="{REED_END_X - 24}" y="{ey - 7}" width="24" height="14" rx="2" fill="#222"/>')
        out.append(f'<rect x="{REED_END_X}" y="{ey - 2.5}" width="16" height="5" fill="#c9c9c9" stroke="#888"/>')
        # the sensor's lead: white, from the block up to its bare copper end
        out.append(f'<path d="M{bx},{by + 18} L{bx},{sy}" fill="none" stroke="#888" stroke-width="6"/>')
        out.append(f'<path d="M{bx},{by + 18} L{bx},{sy}" fill="none" stroke="#f4f4f4" stroke-width="4"/>')
        out.append(f'<rect x="{bx - 3}" y="{by - 8}" width="6" height="28" rx="2" fill="#c87533" stroke="#8a4f1f"/>')
        # the crocodile lead: a clip on the jumper's pin, its wire, a clip on the sensor's bare lead
        out.append(f'<path d="{lead}" fill="none" stroke="#333" stroke-width="9" stroke-linecap="round"/>')
        out.append(f'<path d="{lead}" fill="none" stroke="{COLOURS[clips[k]]}" stroke-width="6" '
                   f'stroke-linecap="round"/>')
        clip_at(out, ax, ey, clips[k], 0)
        clip_at(out, bx, by, clips[k], -90)
    out.append(f'<rect x="{sx}" y="{sy}" width="140" height="48" rx="6" fill="#fafafa" stroke="#777" '
               f'stroke-width="2"/>')
    out.append(f'<text x="{sx + 70}" y="{sy + 30}" class="tiny2">door sensor</text>')
    gap = 40 if rd.get("open") else 0             # "open": the magnet moved away, as the screen says
    out.append(f'<rect x="{sx + 10}" y="{sy + 56 + gap}" width="120" height="36" rx="6" fill="#fafafa" '
               f'stroke="#777" stroke-width="2"/>')
    out.append(f'<text x="{sx + 70}" y="{sy + 79 + gap}" class="tiny2">magnet</text>')
    out.append(f'<text x="{sx + 70}" y="{sy + 116 + gap}" class="tiny2">'
               f'{"magnet away: door open" if gap else "lined up: door shut"}</text>')
    out.append(f'<text x="{REED_END_X - 22}" y="{REED_LANES[1] + 32}" class="tiny2 left">jumper wires</text>')
    out.append(f'<text x="{REED_END_X + 120}" y="{REED_LANES[0] - 22}" class="tiny2">crocodile leads</text>')


def clip_at(out, x, y, colour, angle):
    """A crocodile clip biting at (x, y), its body pointing at angle degrees (0: to the right, -90: up)."""
    out.append(f'<g transform="rotate({angle - 90} {x} {y})">')
    clip(out, x, y, colour, up=True)
    out.append('</g>')


DOOR_TIP_UP = 150               # the door sensor's bare wire ends: this far above its block


def svg_door(out, circuit):
    """The door sensor on its own, on crocodile clips (no breadboard): the sealed sensor block, its two white
    wires up to bare ends under the micro:bit's pins, and its magnet lined up beside it."""
    dr = circuit.get("door")
    if not dr:
        return
    x, y = dr["x"], dr["y"]
    for k, pin in enumerate(dr["pins"]):
        tx, ty = where(f"DOOR{k}", circuit)
        wx = x - 12 + k * 24                     # where the wire leaves the sensor block
        d = f"M{wx},{y} C{wx},{y - 70} {tx},{ty + 90} {tx},{ty + 16}"
        out.append(f'<path d="{d}" fill="none" stroke="#888" stroke-width="7" stroke-linecap="round"/>')
        out.append(f'<path d="{d}" fill="none" stroke="#f4f4f4" stroke-width="4.5" stroke-linecap="round"/>')
        out.append(f'<rect x="{tx - 3}" y="{ty - 14}" width="6" height="30" rx="2" fill="#c87533" stroke="#8a4f1f"/>')
        out.append(f'<text x="{tx + 16}" y="{ty + 34}" class="tiny2 left">bare end</text>')
    out.append(f'<rect x="{x - 100}" y="{y}" width="200" height="56" rx="8" fill="#fafafa" stroke="#777" '
               f'stroke-width="2"/>')
    out.append(f'<text x="{x}" y="{y + 34}" class="tiny2">door sensor (the switch)</text>')
    out.append(f'<rect x="{x + 112}" y="{y + 6}" width="170" height="44" rx="8" fill="#fafafa" stroke="#777" '
               f'stroke-width="2"/>')
    out.append(f'<text x="{x + 197}" y="{y + 33}" class="tiny2">magnet (no wires)</text>')
    out.append(label(x + 91, y + 86, "Lined up side by side, close together: the door's shut"))
    out.append(label(x, y - DOOR_TIP_UP - 50, "either wire on either clip"))


def svg_resistors(out, circuit):
    for r in circuit.get("resistors", []):
        (x0, y0), (x1, y1) = where(r["from"], circuit), where(r["to"], circuit)
        resistor(out, x0, y0, x1, y1, text=None, bands=BANDS_BY_VALUE[r.get("bands", "220")])


def svg_free_leds(out, circuit):
    """An LED on its own (no breadboard): long leg (+) on the left, short leg (-) on the right, with a resistor
    twisted onto the short leg."""
    for l in circuit.get("free_leds", []):
        x, y = l["at"]
        ax, kx = x - 10, x + 10
        # long leg with a kink, short leg
        out.append(f'<path d="M{ax},{y + 12} L{ax},{y + 50} L{ax - 6},{y + 58} L{ax},{y + 66} L{ax},{y + 120}" '
                   f'fill="none" stroke="#9a9a9a" stroke-width="3"/>')
        out.append(f'<line x1="{kx}" y1="{y + 12}" x2="{kx}" y2="{y + 80}" stroke="#9a9a9a" stroke-width="3"/>')
        # the twist where the resistor joins the short leg
        out.append(f'<path d="M{kx - 4},{y + 76} L{kx + 4},{y + 80} L{kx - 4},{y + 84} L{kx + 4},{y + 88}" '
                   f'fill="none" stroke="#777" stroke-width="2"/>')
        if l.get("resistor"):
            resistor(out, kx, y + 84, kx, y + 190, text="resistor")
        # the LED drawn bigger, side on: dome on top, rim with a flat on the right
        fill = COLOURS[l["colour"]]
        dark = LED_DARK.get(l["colour"], "#555")
        out.append(f'<path d="M{x - 20},{y + 12} L{x - 20},{y - 18} A20,20 0 0 1 {x + 20},{y - 18} L{x + 20},{y + 12} Z" '
                   f'fill="{fill}" stroke="{dark}" stroke-width="2"/>')
        out.append(f'<rect x="{x - 25}" y="{y + 6}" width="46" height="8" rx="2" fill="{fill}" stroke="{dark}" '
                   f'stroke-width="2"/>')
        out.append(f'<circle cx="{x - 8}" cy="{y - 22}" r="5" fill="#fff" opacity="0.5"/>')
        out.append(label(ax - 14, y + 100, "+ long leg", anchor="end"))
        out.append(label(kx + 14, y + 40, "− short leg", anchor="start"))


def svg_strip(out, circuit):
    st = circuit.get("strip")
    if not st:
        return
    y = st["y"]
    x = st["x"] + st.get("converter", st.get("jst", {})).get("gap", 0)   # with a converter or lead, the strip sits further along
    length = 40 + (st["leds"] + (1 if st.get("more") else 0)) * STRIP_PITCH   # "more": a ... for the lights not drawn
    out.append(f'<rect x="{x}" y="{y - 50}" width="{length}" height="100" rx="6" fill="#f7f7f7" stroke="#bbb" '
               f'stroke-width="1.5"/>')
    if st.get("cable"):
        svg_cable(out, circuit)
    else:
        for name, key in STRIP_PADS:
            px, py = where(key, circuit)
            out.append(f'<rect x="{px - 10}" y="{py - 4}" width="20" height="16" fill="#d9a441"/>')
            out.append(f'<text x="{px}" y="{py + 30}" class="tiny2">{name}</text>')
    colours = ["#d93030", "#2f9e44", "#f2c600", "#2f6fd9", "#f08c00"]
    ly = y + 22
    for i in range(st["leds"]):
        cx = x + 40 + i * STRIP_PITCH
        lit = colours[i % len(colours)]
        if "frame" in circuit:      # an animated rainbow chase: each frame, every colour moves half a light along
            import colorsys
            hue = ((i * 2 - circuit["frame"]) * RAINBOW_STEP) % 360 / 360
            lit = "#%02x%02x%02x" % tuple(round(v * 255) for v in colorsys.hsv_to_rgb(hue, 0.9, 0.95))
        out.append(f'<circle cx="{cx}" cy="{ly}" r="20" fill="{lit}" opacity="0.25"/>')
        out.append(f'<rect x="{cx - 12}" y="{ly - 12}" width="24" height="24" rx="2" fill="#fff" stroke="#999"/>')
        out.append(f'<circle cx="{cx}" cy="{ly}" r="7" fill="{lit}"/>')
        ax = cx + STRIP_PITCH / 2
        if i < st["leds"] - 1 or st.get("more"):
            out.append(f'<polygon points="{ax - 5},{ly - 6} {ax + 5},{ly} {ax - 5},{ly + 6}" fill="#777"/>')
    if st.get("more"):
        mx = x + 40 + st["leds"] * STRIP_PITCH
        for d in (-14, 0, 14):
            out.append(f'<circle cx="{mx + d}" cy="{ly}" r="4" fill="#777"/>')
    out.append(label(x + length / 2, y + 76, st.get("label", "LED strip (NeoPixel / WS2812): the arrows point away from DIN")))


def svg_fruits(out, circuit):
    """Fruit for a fruit piano: an orange or a banana, with a label under it."""
    for fr in circuit.get("fruits", []):
        x, y = fr["x"], fr["y"]
        if fr["kind"] == "orange":
            out.append(f'<circle cx="{x}" cy="{y}" r="55" fill="#f59f00" stroke="#c46a00" stroke-width="3"/>')
            for dx, dy in ((-20, -18), (14, -26), (24, 8), (-8, 20), (-30, 10), (6, -2), (30, -10), (-14, -4)):
                out.append(f'<circle cx="{x + dx}" cy="{y + dy}" r="2" fill="#d97800"/>')
            out.append(f'<path d="M{x + 2},{y - 54} q16,-18 30,-6 q-14,10 -30,6 Z" fill="#2f9e44"/>')
        else:
            out.append(f'<path d="M{x - 70},{y - 30} C{x - 40},{y + 50} {x + 50},{y + 60} {x + 90},{y - 6} '
                       f'C{x + 50},{y + 30} {x - 30},{y + 20} {x - 56},{y - 38} Z" fill="#f2d024" stroke="#b08f00" '
                       f'stroke-width="3" stroke-linejoin="round"/>')
            out.append(f'<path d="M{x - 70},{y - 30} l-8,-12 l12,-6 l10,10 Z" fill="#6b5310"/>')
        out.append(label(x, y + 92, fr["label"]))


def svg_aux(out, circuit):
    """A 3.5 mm aux cable's plug, lying flat, tip to the left, its cable running to a speaker on the right."""
    a = circuit.get("aux")
    if not a:
        return
    x, y = a["x"], a["y"]
    metal, dark = "#c9c9c9", "#888"
    out.append(f'<path d="M{x + 30},{y - 12} L{x + 12},{y - 12} Q{x},{y} {x + 12},{y + 12} L{x + 30},{y + 12} Z" '
               f'fill="{metal}" stroke="{dark}" stroke-width="2"/>')                              # the tip
    out.append(f'<rect x="{x + 30}" y="{y - 12}" width="8" height="24" fill="#222"/>')           # black rings between
    out.append(f'<rect x="{x + 38}" y="{y - 12}" width="34" height="24" fill="{metal}" stroke="{dark}" stroke-width="2"/>')
    out.append(f'<rect x="{x + 72}" y="{y - 12}" width="8" height="24" fill="#222"/>')
    out.append(f'<rect x="{x + 80}" y="{y - 14}" width="150" height="28" fill="{metal}" stroke="{dark}" stroke-width="2"/>')
    out.append(f'<rect x="{x + 230}" y="{y - 22}" width="110" height="44" rx="10" fill="#333"/>')  # the handle
    sx, sy = 700, y - 70                                                                          # the speaker
    out.append(f'<path d="M{x + 340},{y} C{x + 420},{y} {sx - 80},{sy + 80} {sx},{sy + 80}" fill="none" '
               f'stroke="#333" stroke-width="10" stroke-linecap="round"/>')
    out.append(f'<rect x="{sx}" y="{sy}" width="150" height="190" rx="14" fill="#444" stroke="#222" stroke-width="2"/>')
    out.append(f'<circle cx="{sx + 75}" cy="{sy + 75}" r="50" fill="#2b2b2b" stroke="#666" stroke-width="4"/>')
    out.append(f'<circle cx="{sx + 75}" cy="{sy + 75}" r="16" fill="#555"/>')
    out.append(f'<circle cx="{sx + 30}" cy="{sy + 160}" r="7" fill="#111" stroke="#999" stroke-width="2"/>')
    out.append(f'<text x="{sx + 44}" y="{sy + 165}" class="tiny2 left" fill="#eee">AUX IN</text>')
    out.append(label(x + 22, y + 46, "tip"))
    out.append(label(x + 55, y + 76, "ring: not used"))
    out.append(label(x + 155, y + 46, "sleeve"))
    out.append(label(x + 285, y + 52, "aux cable (3.5 mm)"))
    out.append(label(sx + 75, sy + 222, "a speaker with an AUX IN socket"))


def svg_cable(out, circuit):
    """How the crocodile clips reach the strip. With "jst": a 3-pin JST lead plugged onto the strip's own plug, its three
    wires stripped at the ends for the clips. With "converter": the Grove plug, with male-to-male jumper wires pushed in."""
    st = circuit["strip"]
    x, y = st["x"], st["y"]
    out.append(f'<rect x="{x - 40}" y="{y - 24}" width="44" height="48" rx="5" fill="#f4f4f4" stroke="#888" '
               f'stroke-width="1.5"/>')
    conv = st.get("converter")
    jst = st.get("jst")
    if jst:
        sx = x + jst["gap"]                           # where the strip starts
        out.append(f'<path d="M{x + 4},{y} C{x + 60},{y} {sx - 90},{y} {sx - 34},{y}" fill="none" stroke="#333" '
                   f'stroke-width="12" stroke-linecap="round"/>')
        out.append(f'<rect x="{sx - 36}" y="{y - 16}" width="36" height="32" rx="4" fill="#444" stroke="#222"/>')
        out.append(f'<text x="{x - 18}" y="{y + 52}" class="tiny2">JST plug</text>')
        out.append(f'<text x="{(x + sx) / 2 + 15}" text-anchor="middle" y="{y - 46}" class="tiny2">the strip’s own plug</text>')
        for i, line in enumerate(("a 3-pin JST lead,", "its wires' ends", "stripped bare")):
            out.append(f'<text x="{x - 90}" y="{y - 150 + i * 20}" class="tiny2">{line}</text>')
    elif conv:
        sx = x + conv["gap"]                          # where the strip starts
        out.append(f'<path d="M{x + 4},{y} C{x + 60},{y} {sx - 90},{y} {sx - 34},{y}" fill="none" stroke="#333" '
                   f'stroke-width="12" stroke-linecap="round"/>')
        out.append(f'<rect x="{sx - 36}" y="{y - 16}" width="36" height="32" rx="4" fill="#444" stroke="#222"/>')
        out.append(f'<text x="{x - 18}" y="{y + 52}" class="tiny2">Grove plug</text>')
        out.append(f'<text x="{(x + sx) / 2 + 15}" text-anchor="middle" y="{y - 46}" class="tiny2">converter</text>')
        out.append(f'<text x="{(x + sx) / 2 + 15}" text-anchor="middle" y="{y - 26}" class="tiny2">(came with the strip)</text>')
        for i, line in enumerate(("male-to-male", "jumper wires,", "pushed into", "the Grove plug")):
            out.append(f'<text x="{x - 90}" y="{y - 150 + i * 20}" class="tiny2">{line}</text>')
    if jst and "plug" in jst:                     # the lead's real wire order across its plug, left to right
        order = [(key, st["cable"][key]) for key in jst["plug"]]
    else:
        order = sorted(st["cable"].items(), key=lambda kv: PIN_X[kv[1][2]])
    for k, (key, (name, colour, _)) in enumerate(order):
        tx, ty = where(key, circuit)
        wx = x - 32 + k * 14                         # where the wire leaves the top of the plug
        by = ty + 44                                 # the bottom of the pin's plastic
        d = f"M{wx},{y - 24} C{wx},{y - 170} {tx},{by + 130} {tx},{by}"
        out.append(f'<path d="{d}" fill="none" stroke="#333" stroke-width="7" stroke-linecap="round" opacity="0.85"/>')
        out.append(f'<path d="{d}" fill="none" stroke="{COLOURS[colour]}" stroke-width="4.5" stroke-linecap="round"/>')
        if jst:                                      # a stripped end: bare copper strands
            out.append(f'<rect x="{tx - 3}" y="{ty - 14}" width="6" height="30" rx="2" fill="#c87533" stroke="#8a4f1f"/>')
        else:                                        # a jumper wire's plastic and pin
            out.append(f'<rect x="{tx - 7}" y="{ty + 10}" width="14" height="34" rx="2" fill="#222"/>')
            out.append(f'<rect x="{tx - 2.5}" y="{ty - 14}" width="5" height="26" fill="#c9c9c9" stroke="#888"/>')
        out.append(f'<text x="{tx + 16}" y="{ty + 34}" class="tiny2 left">{name}</text>')


def clip(out, x, y, colour, up):
    """A crocodile clip's jaws, biting at (x, y). up: the clip comes from below (True) or above."""
    c = COLOURS[colour]
    d = 1 if up else -1
    out.append(f'<path d="M{x - 9},{y + d * 34} L{x - 7},{y - d * 6} L{x},{y - d * 12} L{x + 7},{y - d * 6} '
               f'L{x + 9},{y + d * 34} Z" fill="{c}" stroke="#222" stroke-width="2"/>')
    out.append(f'<line x1="{x}" y1="{y - d * 10}" x2="{x}" y2="{y + d * 30}" stroke="#222" stroke-width="1.5"/>')


def svg_wires(out, circuit):
    for w in circuit["wires"]:
        (x0, y0), (x1, y1) = where(w["from"], circuit), where(w["to"], circuit)
        if "controls" in w:
            (c0x, c0y), (c1x, c1y) = w["controls"]
        elif "arch" in w:            # a long wire along the rows: arched up over the holes, so it can't hide them
            top = min(y0, y1) - w["arch"]
            c0x, c0y, c1x, c1y = x0 + (x1 - x0) * 0.1, top, x1 - (x1 - x0) * 0.1, top
        else:
            dy = y1 - y0
            bend = max(abs(dy) * 0.5, 30) * (1 if dy >= 0 else -1)
            c0x, c0y, c1x, c1y = x0, y0 + bend, x1, y1 - bend
        d = f"M{x0},{y0} C{c0x},{c0y} {c1x},{c1y} {x1},{y1}"
        colour = COLOURS[w["colour"]]
        i = circuit["wires"].index(w)
        faded = i in circuit.get("faded", ())
        if i in circuit.get("glow", ()):
            out.append(f'<path d="{d}" fill="none" stroke="#ffd43b" stroke-width="22" stroke-linecap="round" '
                       f'opacity="0.75"/>')
        if faded:
            out.append('<g opacity="0.3">')
        out.append(f'<path d="{d}" fill="none" stroke="#333" stroke-width="9" stroke-linecap="round" '
                   f'opacity="0.85"/>')
        out.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="6" stroke-linecap="round"/>')
        ends = {"both": (True, True), "from": (True, False), "none": (False, False)}[w["clip"]]
        for (x, y), has_clip, toward in (((x0, y0), ends[0], c0y), ((x1, y1), ends[1], c1y)):
            if has_clip:
                clip(out, x, y, w["colour"], up=toward > y)
            else:
                out.append(f'<rect x="{x - 6}" y="{y - 6}" width="12" height="12" rx="2" fill="#222"/>')
        if faded:
            out.append('</g>')


def svg_notes(out, circuit, y):
    out.append(f'<text x="{BB_X}" y="{y}" class="head left">{circuit.get("notes_head", "The wires")}</text>')
    for colour, text in circuit["notes"]:
        y += 26
        if colour == "LED":
            cx, cy = BB_X + 17, y - 12
            out.append(f'<line x1="{cx - 5}" y1="{cy}" x2="{cx - 5}" y2="{cy + 30}" stroke="#9a9a9a" stroke-width="2.5"/>')
            out.append(f'<line x1="{cx + 5}" y1="{cy}" x2="{cx + 5}" y2="{cy + 20}" stroke="#9a9a9a" stroke-width="2.5"/>')
            out.append(f'<path d="M{cx + 7},{cy - 7.1} A10,10 0 1 0 {cx + 7},{cy + 7.1} Z" fill="#d93030" '
                       f'stroke="#8a1010" stroke-width="2"/>')
            out.append(f'<text x="{cx - 13}" y="{cy + 30}" class="tiny">+</text>')
            out.append(f'<text x="{cx + 14}" y="{cy + 24}" class="tiny">−</text>')
        elif colour == "warn":
            out.append(f'<polygon points="{BB_X + 17},{y - 20} {BB_X + 34},{y + 4} {BB_X},{y + 4}" fill="#f2c600" '
                       f'stroke="#222" stroke-width="1.5"/>')
            out.append(f'<text x="{BB_X + 17}" y="{y + 1}" class="tiny">!</text>')
            out.append(f'<text x="{BB_X + 50}" y="{y}" class="note left warn">{text}</text>')
            continue
        elif colour:
            out.append(f'<line x1="{BB_X}" y1="{y - 5}" x2="{BB_X + 34}" y2="{y - 5}" stroke="#333" '
                       f'stroke-width="9" stroke-linecap="round"/>')
            out.append(f'<line x1="{BB_X}" y1="{y - 5}" x2="{BB_X + 34}" y2="{y - 5}" '
                       f'stroke="{COLOURS[colour]}" stroke-width="6" stroke-linecap="round"/>')
        else:
            y -= 6
        out.append(f'<text x="{BB_X + 50}" y="{y}" class="note left">{text}</text>')
    if circuit.get("shaded_note"):
        y += 34
        out.append(f'<text x="{BB_X}" y="{y}" class="note left">Shaded: each numbered line of five holes '
                   f'(a–e, or f–j) is joined inside the breadboard.</text>')
    return y


STYLE = """
text { font-family: Segoe UI, Helvetica, Arial, sans-serif; text-anchor: middle; }
.title { font-size: 24px; font-weight: 600; fill: #222; }
.mb { font-size: 16px; fill: #ddd; font-weight: 600; }
.small { font-size: 13px; fill: #aaa; font-weight: 400; }
.pin { font-size: 14px; fill: #ddd; font-weight: 600; }
.pin2 { font-size: 11px; fill: #ddd; }
.plug { font-size: 8.5px; fill: #fff; font-weight: 700; }
.small2 { font-size: 13px; fill: #aaa; font-weight: 400; }
.on { fill: #ffd43b; font-weight: 700; }
.num { font-size: 10px; fill: #999; }
.rail { font-size: 18px; font-weight: 700; }
.label { font-size: 14px; fill: #222; font-weight: 600; }
.tiny { font-size: 14px; fill: #222; font-weight: 700; }
.tiny2 { font-size: 12px; fill: #444; font-weight: 600; }
.head { font-size: 17px; font-weight: 600; fill: #222; }
.note { font-size: 14px; fill: #333; }
.warn { font-weight: 700; fill: #b00; }
.oled { font-family: Consolas, monospace; font-size: 22px; fill: #8fd3ff; }
.oledpin { font-size: 9px; fill: #fff; font-weight: 700; }
.left { text-anchor: start; }
.end { text-anchor: end; }
"""


def build_svg(circuit):
    """The whole picture, as SVG text, and its height."""
    width = circuit.get("width", WIDTH)     # wider than usual: the drawing stays put, with more room on the right
    out = [f"<style>{STYLE}</style>", "BACKGROUND",
           f'<text x="{width / 2}" y="40" class="title">{circuit["title"]}</text>']
    shift = 0
    if circuit.get("microbit") is False:
        shift = BB_Y - 80                  # nothing above the breadboard, so move it all up
        out.append(f'<g transform="translate(0 {-shift})">')
    elif circuit.get("breakout"):
        svg_breakout(out, circuit)
        svg_microbit_plugged(out)
    else:
        svg_microbit(out, circuit)
    bottom = MB_BOTTOM
    if circuit.get("breadboard"):
        svg_breadboard(out, circuit)
        bottom = BB_Y + BB_H
    if circuit.get("plug"):
        svg_plug(out, circuit)
    svg_resistors(out, circuit)
    svg_leds(out, circuit)
    svg_rgb(out, circuit)
    svg_oled(out, circuit)
    svg_button(out, circuit)
    svg_knob(out, circuit)
    svg_modules(out, circuit)
    svg_reed(out, circuit)
    for m in modules(circuit):
        bottom = max(bottom, module_bottom(m, circuit))
    if circuit.get("reed"):
        bottom = max(bottom, REED_SENSOR_Y + 190)
    if circuit.get("knob"):
        bottom = max(bottom, where(circuit["knob"]["legs"][0], circuit)[1] + 140)
    if circuit.get("oled"):
        bottom = max(bottom, where(circuit["oled"]["pins"][0], circuit)[1] - 16 + OLED_SIZE + 40)
    svg_free_leds(out, circuit)
    if circuit.get("free_leds"):
        bottom = max(bottom, max(l["at"][1] for l in circuit["free_leds"]) + 250)
    svg_aux(out, circuit)
    if circuit.get("aux"):
        bottom = max(bottom, circuit["aux"]["y"] + 160)
    svg_door(out, circuit)
    if circuit.get("door"):
        bottom = max(bottom, circuit["door"]["y"] + 100)
    svg_fruits(out, circuit)
    if circuit.get("fruits"):
        bottom = max(bottom, max(fr["y"] for fr in circuit["fruits"]) + 100)
    svg_strip(out, circuit)
    if circuit.get("strip"):
        bottom = max(bottom, circuit["strip"]["y"] + 90)
    svg_wires(out, circuit)
    if circuit.get("breakout"):
        svg_pin_labels(out, circuit)
    if circuit.get("plug"):
        svg_plug_labels(out, circuit)
    height = round(svg_notes(out, circuit, bottom + 50) + 40) - shift
    if shift:
        out.append('</g>')
    out[1] = f'<rect width="{width}" height="{height}" fill="#fff"/>'
    out.insert(0, f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
                  f'viewBox="0 0 {width} {height}">')
    out.append("</svg>")
    return "\n".join(out), height


def find_browser():
    for path in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                 r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
                 r"C:\Program Files\Google\Chrome\Application\chrome.exe"):
        if Path(path).exists():
            return path
    for name in ("msedge", "google-chrome", "chromium", "chrome"):
        if shutil.which(name):
            return shutil.which(name)
    return None


def make_png(svg_path, png_path, height, width=WIDTH):
    browser = find_browser()
    if not browser:
        print("no Edge or Chrome found, so no PNG (the SVG is fine on its own)")
        return
    png_path.unlink(missing_ok=True)   # so a PNG left from before can't pass for a new one
    for attempt in range(3):           # Edge now and then returns without writing it: try again
        # Its own throwaway profile: without one, a browser already open can take the job and quietly write nothing.
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:   # Edge can still hold it a moment
            subprocess.run([browser, "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                            f"--user-data-dir={profile}", f"--window-size={width},{height}", f"--screenshot={png_path}",
                            svg_path.as_uri()], capture_output=True)
            for _ in range(20):
                if png_path.exists():
                    break
                time.sleep(0.5)
        if png_path.exists():
            break
    if not png_path.exists():
        raise SystemExit(f"the browser didn't write {png_path}")
    print(f"wrote {png_path}")


def main():
    only = set(sys.argv[1:])
    for name, (course, circuit) in DIAGRAMS.items():
        if only and name not in only:
            continue
        out_dir = MICROBIT_DIR / course / "diagrams"
        out_dir.mkdir(exist_ok=True)
        if circuit.get("frames"):
            make_gif(name, circuit, out_dir / f"{name}.gif")
            continue
        svg, height = build_svg(circuit)
        svg_path = out_dir / f"{name}.svg"
        svg_path.write_text(svg, encoding="utf-8", newline="\n")
        print(f"wrote {svg_path}")
        make_png(svg_path, out_dir / f"{name}.png", height, circuit.get("width", WIDTH))


def make_gif(name, circuit, gif_path):
    """An animated diagram: one picture per frame (circuit["frame"] = 0, 1, 2...), each made the same way as the
    others (SVG, then a PNG from the browser), stitched into a looping GIF by ffmpeg, half the PNGs' size."""
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise SystemExit(f"{name}: an animated diagram needs ffmpeg")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        tmp = Path(tmp)
        for f in range(circuit["frames"]):
            svg, height = build_svg(dict(circuit, frame=f))
            svg_path = tmp / f"{name}_{f:02d}.svg"
            svg_path.write_text(svg, encoding="utf-8", newline="\n")
            make_png(svg_path, tmp / f"frame_{f:02d}.png", height, circuit.get("width", WIDTH))
        fps = 1000 / circuit.get("frame_ms", 150)
        width = circuit.get("width", WIDTH)
        subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-framerate", f"{fps:.3f}", "-i", str(tmp / "frame_%02d.png"),
                        "-vf", f"scale={width}:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=256:stats_mode=full[p];"
                               "[b][p]paletteuse=dither=none", "-loop", "0", str(gif_path)], check=True)
    print(f"wrote {gif_path}")


if __name__ == "__main__":
    main()
