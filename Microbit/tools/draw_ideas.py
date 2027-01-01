"""Draw the idea pictures for the micro:bit handouts: how an idea works, rather than how to wire it (an echo, a
replay attack, Alice, Bob and Eve, the paint trick...). An SVG, plus a PNG made from it, for each one.

Run from the top folder:   python Microbit/tools/draw_ideas.py              (all of them)
                           python Microbit/tools/draw_ideas.py paint echo   (just these)

Each picture goes in its course's ideas/ folder. Change a picture here and rerun: never edit the SVG or PNG by hand.
The wiring diagrams are drawn by draw_wiring.py, in the same style.

    micro:bits: Blocks to Python, ideas/:
        radio_groups     Week 2: micro:bits only hear their own radio group (and radio_groups.gif: "hi" scrolling across)
        what_conducts    Week 2: testing what conducts with two crocodile clips
        pressure_pad     Week 2: a pressure pad: two foils that touch when you press
        door_alarm       Week 2: a door sensor on a box: open it, and the partner's siren goes off
        touch_sensor     Week 2: three ways to join pin 1 to GND: clip to clip, your fingers, and fruit (at home)
        foil_sensor      Week 2: a door sensor made of two tabs of foil, shut and open
        remote_alarm     Week 2: the sensor micro:bit sends ALARM, the alarm micro:bit flashes its strip and plays a siren
        caesar_shift     Week 4: the alphabet moved 3 along, and RIVER as ULYHU
        codebook         Week 4: two spies with the same codebook, a number on the radio, a listener who learns nothing
        message_list     Week 4: a list of numbers sent one at a time, each looked up in the codebook
        cipher_key       Week 4: a key added before sending and taken away after, and the enemy's wrong message
        double_cipher    Week 4: the same numbers read with the real key and with the fake one
        headphone_plug   Week 2: where the crocodile clips go on a speaker's or headphones' plug
        blocks_to_python Week 3: one block, two jobs: on shake's when and what to do, in the dice's blocks and its Python
        python_keys      Week 3: the keys for typing Python: indents, and the symbols that need Shift
        read_the_code    Week 4: read it, guess, run it, check
        treasure_hunt    Week 6: the detector's number goes up as you get closer to the beacon
        rubber_duck      Week 6: explain your code out loud, and spot the bug
        data_log         Week 5: on battery, the micro:bit writes a row of readings every 10 seconds
        tune_as_text     Week 5: a tune is text: "C4:4" is the note, which C, and how long (in ticks)
        choose_story     Week 5: the talking adventure: its places, and where A and B go
        story_bag        Week 5: a bag of things for the adventure, a list (Challenge 6)
    micro:bits: micro:bit to Pico, ideas/:
        circuit_or_code  Week 1: find out whether the bug's in the circuit or the code
        binary_count     Week 1: three LEDs count in binary
        echo             Week 3: how the robot's distance sensor measures, with an echo
        drivers          Week 2: your program, the driver, the part; and where drivers come from
        screen_dashboard Week 2: the micro:bit's sensors as words and numbers on the screen
        screen_etch      Week 2: the Etch-a-Sketch's line on the screen
        screen_house     Week 2: a house drawn on the screen (a challenge)
        game_of_life     Week 2: a glider in the Game of Life
        sense_think_act  Week 3: every robot senses, thinks and acts, over and over
        tank_steer       Week 3: two wheels, two speeds: straight, a curve, a spin
        line_follow      Week 4: two line sensors and three ifs
        screen_button    Week 5: the remote's button number on the screen, and a face
        record_replay    Week 5: record a remote's code, then play it back
        replay_attack    Week 5: the spy copies the robot's radio message, and the robot obeys
        rolling_code     Week 5: a new message every time, so a copy is no use
        brute_force      Week 6: all 16 safe codes
        fool_sensors     Week 6: what each sensor sees, and how it's fooled
        alice_bob_eve    Week 6: a Caesar-scrambled message: Bob can read it, Eve can't
        end_to_end       Week 6: what the servers in the middle can see, with and without end-to-end encryption
        paint            Week 6: the paint trick: agree a secret colour while Eve watches
        phishing         Week 6: the signs of a phishing message
"""
import shutil
import subprocess
import time
import tempfile
import sys
from pathlib import Path
from xml.sax.saxutils import escape

MICROBIT_DIR = Path(__file__).resolve().parent.parent
BLOCKS = "1 - Microbits - Blocks to Python"
HACKERS = "2 - Microbits - Microbit to Pico"
WIDTH = 1000

STYLE = """
text { font-family: Segoe UI, Helvetica, Arial, sans-serif; text-anchor: middle; fill: #222; }
.title { font-size: 26px; font-weight: 600; }
.name { font-size: 17px; font-weight: 600; }
.sub { font-size: 14px; fill: #555; }
.msg { font-family: Consolas, Menlo, monospace; font-size: 16px; font-weight: 700; }
.note { font-size: 16px; fill: #333; text-anchor: start; }
.big { font-size: 22px; font-weight: 700; }
.ok { fill: #1a7f37; font-weight: 700; }
.no { fill: #b00; font-weight: 700; }
"""

RED, GREEN, BLUE, PURPLE, GREY, ORANGE = "#d93030", "#2f9e44", "#3b6fd8", "#8b3fd1", "#888", "#e8590c"
PAINT = {"yellow": "#ffd43b", "red": "#e03131", "blue": "#1c7ed6", "orange": "#fd7e14", "green": "#37b24d",
         "brown": "#8b5a2b"}


class Pic:
    def __init__(self, title, height, width=WIDTH):
        self.height, self.width = height, width     # a wider picture than the rest only where it needs the room
        self.out = [f'<text x="{width / 2}" y="44" class="title">{escape(title)}</text>']

    def add(self, s):
        self.out.append(s)

    def text(self, x, y, t, cls="sub", **kw):
        # As a style, so it wins over the stylesheet (font_size="11px", text_anchor="start", fill="#b00").
        style = ";".join(f'{k.replace("_", "-")}:{v}' for k, v in kw.items())
        extra = f' style="{style}"' if style else ""
        self.add(f'<text x="{x}" y="{y}" class="{cls}"{extra}>{escape(t)}</text>')

    # ---- things ----
    def microbit(self, x, y, name=None, sub=None, face=None):
        """A micro:bit, centred on x, its top at y. face: a list of 5 strings of 5, '#' lit."""
        self.add(f'<rect x="{x - 55}" y="{y}" width="110" height="86" rx="10" fill="#1f1f1f"/>')
        self.add(f'<rect x="{x - 55}" y="{y + 70}" width="110" height="16" rx="3" fill="#c9a227"/>')
        rows = face or [".....", ".....", ".....", ".....", "....."]
        for r, row in enumerate(rows):
            for c, ch in enumerate(row):
                lit = ch == "#"
                self.add(f'<rect x="{x - 26 + c * 11}" y="{y + 10 + r * 11}" width="5" height="8" rx="1" '
                         f'fill="{"#ff3b3b" if lit else "#3a3a3a"}"/>')
        self.add(f'<circle cx="{x - 42}" cy="{y + 36}" r="7" fill="#777"/><circle cx="{x + 42}" cy="{y + 36}" r="7" fill="#777"/>')
        self._names(x, y + 112, name, sub)

    def person(self, x, y, name, colour, sub=None):
        """A person, centred on x, the top of their head at y."""
        self.add(f'<circle cx="{x}" cy="{y + 22}" r="22" fill="{colour}"/>')
        self.add(f'<path d="M{x - 38},{y + 100} Q{x - 38},{y + 50} {x},{y + 50} Q{x + 38},{y + 50} {x + 38},{y + 100} Z" '
                 f'fill="{colour}"/>')
        self._names(x, y + 124, name, sub)

    def remote(self, x, y, name="remote", sub=None):
        self.add(f'<rect x="{x - 24}" y="{y}" width="48" height="100" rx="12" fill="#333"/>')
        self.add(f'<circle cx="{x}" cy="{y + 12}" r="4" fill="#c33"/>')
        for r in range(4):
            for c in range(3):
                self.add(f'<circle cx="{x - 12 + c * 12}" cy="{y + 32 + r * 16}" r="4" fill="#aaa"/>')
        self._names(x, y + 124, name, sub)

    def light_strip(self, x, y, name="the light strip", sub=None, lit=True, n=9):
        """A USB light strip, centred on x, its top at y: the strip, its little infrared receiver box, and the USB plug."""
        colours = ["#ff3b3b", "#ffd43b", "#51cf66", "#4dabf7", "#cc5de8"]
        w = n * 26
        self.add(f'<rect x="{x - w / 2}" y="{y + 20}" width="{w}" height="26" rx="6" fill="#f1f3f5" stroke="#adb5bd" stroke-width="2"/>')
        for i in range(n):
            cx = x - w / 2 + 13 + i * 26
            if lit:
                c = colours[i % len(colours)]
                self.add(f'<circle cx="{cx}" cy="{y + 33}" r="11" fill="{c}" opacity="0.35"/>')
                self.add(f'<circle cx="{cx}" cy="{y + 33}" r="6" fill="{c}"/>')
            else:
                self.add(f'<circle cx="{cx}" cy="{y + 33}" r="6" fill="#ced4da"/>')
        bx = x - w / 2 - 44
        self.add(f'<path d="M{bx + 30},{y + 33} L{x - w / 2},{y + 33}" stroke="#333" stroke-width="3"/>')
        self.add(f'<rect x="{bx}" y="{y + 18}" width="30" height="30" rx="5" fill="#333"/>')
        self.add(f'<circle cx="{bx}" cy="{y + 33}" r="6" fill="#555"/>')
        self.add(f'<path d="M{bx + 15},{y + 48} Q{bx + 15},{y + 80} {bx - 10},{y + 84}" stroke="#333" stroke-width="3" fill="none"/>')
        self.add(f'<rect x="{bx - 28}" y="{y + 78}" width="20" height="12" rx="2" fill="#868e96"/>')
        self._names(x - 22, y + 112, name, sub)

    def door(self, x, y, name="door", sub=None, open_=False):
        self.add(f'<rect x="{x - 40}" y="{y}" width="80" height="110" fill="#e9ecef" stroke="#555" stroke-width="3"/>')
        if open_:
            self.add(f'<path d="M{x - 40},{y} L{x + 10},{y + 12} L{x + 10},{y + 122} L{x - 40},{y + 110} Z" '
                     f'fill="#a0522d" stroke="#5a2d0c" stroke-width="2"/>')
        else:
            self.add(f'<rect x="{x - 36}" y="{y + 4}" width="72" height="102" fill="#a0522d" stroke="#5a2d0c" stroke-width="2"/>')
            self.add(f'<circle cx="{x + 24}" cy="{y + 58}" r="5" fill="#ffd43b"/>')
        self._names(x, y + 134, name, sub)

    def server(self, x, y, name="the company's servers", sub=None):
        for i in range(3):
            self.add(f'<rect x="{x - 50}" y="{y + i * 30}" width="100" height="26" rx="4" fill="#495057"/>')
            self.add(f'<circle cx="{x + 36}" cy="{y + 13 + i * 30}" r="4" fill="#51cf66"/>')
        self._names(x, y + 116, name, sub)

    def phone(self, x, y, name, sub=None, screen=None):
        self.add(f'<rect x="{x - 32}" y="{y}" width="64" height="110" rx="10" fill="#222"/>')
        self.add(f'<rect x="{x - 26}" y="{y + 10}" width="52" height="86" rx="3" fill="#e7f5ff"/>')
        if screen:
            self.text(x, y + 58, screen, "msg", font_size="10px")
        self._names(x, y + 134, name, sub)

    def sensor(self, x, y, name="distance sensor", sub=None):
        self.add(f'<rect x="{x - 70}" y="{y}" width="140" height="64" rx="6" fill="#1f4f9a"/>')
        for dx in (-34, 34):
            self.add(f'<circle cx="{x + dx}" cy="{y + 32}" r="22" fill="#ccc"/><circle cx="{x + dx}" cy="{y + 32}" r="15" fill="#333"/>')
        self._names(x, y + 90, name, sub)

    def hand(self, x, y, name="your hand"):
        """An open hand, palm towards the left: four fingers up, the thumb out to the side, and a wrist below."""
        skin = 'fill="#f1c27d" stroke="#c68642" stroke-width="2"'
        for dx, top in ((-21, 12), (-7, 0), (7, 4), (21, 18)):          # the fingers, the middle one tallest
            self.add(f'<rect x="{x + dx - 6.5}" y="{y + top}" width="13" height="{60 - top}" rx="6.5" {skin}/>')
        self.add(f'<rect x="{x - 29}" y="{y + 40}" width="58" height="56" rx="14" {skin}/>')   # the palm
        self.add(f'<rect x="{x - 52}" y="{y + 54}" width="40" height="14" rx="7" {skin} '
                 f'transform="rotate(-35 {x - 16} {y + 68})"/>')                                # the thumb
        self.add(f'<rect x="{x - 16}" y="{y + 92}" width="32" height="22" {skin}/>')           # the wrist
        self.add(f'<rect x="{x - 27}" y="{y + 42}" width="54" height="40" rx="12" fill="#f1c27d"/>')  # hide the joins
        self._names(x, y + 134, name, None)

    def blob(self, x, y, colour, name=None, r=30):
        self.add(f'<path d="M{x - r},{y} C{x - r},{y - r * 1.2} {x + r},{y - r * 1.2} {x + r},{y} '
                 f'C{x + r},{y + r} {x - r},{y + r} {x - r},{y} Z" fill="{PAINT[colour]}" stroke="#333" stroke-width="1.5"/>')
        if name:
            self.text(x, y + r + 24, name)

    def robot(self, x, y, angle=0, name=None, sub=None, left=None, right=None, under=None, lights=None):
        """The club's robot from above, centred on (x, y), its front pointing up (angle turns it, in degrees).
        left, right: each wheel's arrow, a number from -100 (backwards) to 100 (forwards), or None for no arrow.
        under: (left, right) True where a line sensor sees black, drawn as dots at the front underneath.
        lights: (left, right) headlight colours."""
        g = []
        g.append(f'<rect x="{x - 46}" y="{y - 62}" width="92" height="124" rx="18" fill="#2b8a3e" stroke="#1b5e20" stroke-width="2"/>')
        for dx in (-58, 46):     # the wheels, at the back half
            g.append(f'<rect x="{x + dx}" y="{y - 6}" width="12" height="48" rx="4" fill="#222"/>')
        g.append(f'<rect x="{x - 28}" y="{y - 40}" width="56" height="44" rx="5" fill="#1f1f1f"/>')     # the micro:bit
        g.append(f'<rect x="{x - 28}" y="{y - 4}" width="56" height="8" rx="2" fill="#c9a227"/>')
        for dx in (-16, 16):     # the ultrasonic sensor's two "eyes", at the front
            g.append(f'<circle cx="{x + dx}" cy="{y - 70}" r="11" fill="#ccc" stroke="#555" stroke-width="2"/>')
        if lights:
            for dx, c in zip((-38, 38), lights):
                g.append(f'<circle cx="{x + dx}" cy="{y - 54}" r="12" fill="{c}" opacity="0.35"/><circle cx="{x + dx}" cy="{y - 54}" r="6" fill="{c}"/>')
        if under:
            for dx, black in zip((-10, 10), under):
                g.append(f'<circle cx="{x + dx}" cy="{y - 50}" r="6" fill="{"#ffd43b" if black else "#fff"}" stroke="#b08900" stroke-width="2"/>')
        for dx, speed in ((-52, left), (52, right)):
            if speed:
                import math
                n = abs(speed) * 0.7
                y0, y1 = (y + 40, y + 40 - n) if speed > 0 else (y - 10, y - 10 + n)
                g.append(f'<path d="M{x + dx},{y0} L{x + dx},{y1}" stroke="{ORANGE}" stroke-width="6" stroke-linecap="round"/>')
                tip = y1 - 10 if speed > 0 else y1 + 10
                g.append(f'<polygon points="{x + dx},{tip} {x + dx - 10},{y1} {x + dx + 10},{y1}" fill="{ORANGE}"/>')
        self.add(f'<g transform="rotate({angle} {x} {y})">' + "".join(g) + "</g>")
        self._names(x, y + 110, name, sub)

    def _names(self, x, y, name, sub):
        if name:
            self.text(x, y, name, "name")
        if sub:
            for i, line in enumerate(sub.split("\n")):
                self.text(x, y + 22 + i * 19, line)

    # ---- messages ----
    def arrow(self, x0, y0, x1, y1, colour="#333", dash=None, width=4, wave=False):
        """An arrow from (x0, y0) to (x1, y1). wave: drawn as a wiggle, for radio, light or sound."""
        import math
        a = math.atan2(y1 - y0, x1 - x0)
        hx, hy = x1 - 14 * math.cos(a), y1 - 14 * math.sin(a)
        if wave:
            n = max(int(math.hypot(hx - x0, hy - y0) / 16), 2)
            px, py = -math.sin(a), math.cos(a)
            pts = []
            for i in range(n * 4 + 1):
                t = i / (n * 4)
                off = 6 * math.sin(t * n * 2 * math.pi)
                pts.append(f"{x0 + (hx - x0) * t + px * off:.1f},{y0 + (hy - y0) * t + py * off:.1f}")
            d = "M" + " L".join(pts)
        else:
            d = f"M{x0},{y0} L{hx:.1f},{hy:.1f}"
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round"{dash_attr}/>')
        l, s = 16, 0.45
        self.add(f'<polygon points="{x1},{y1} {x1 - l * math.cos(a - s):.1f},{y1 - l * math.sin(a - s):.1f} '
                 f'{x1 - l * math.cos(a + s):.1f},{y1 - l * math.sin(a + s):.1f}" fill="{colour}"/>')

    def bubble(self, x, y, t, colour="#333", fill="#fff"):
        w = len(t) * 10 + 24
        self.add(f'<rect x="{x - w / 2}" y="{y - 20}" width="{w}" height="30" rx="8" fill="{fill}" stroke="{colour}" stroke-width="2"/>')
        self.text(x, y, t, "msg", fill=colour)

    def notes(self, y, lines):
        for i, line in enumerate(lines):
            self.text(60, y + i * 26, line, "note")

    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" '
                f'viewBox="0 0 {self.width} {self.height}"><style>{STYLE}</style>'
                f'<rect width="{self.width}" height="{self.height}" fill="#fff"/>' + "\n".join(self.out) + "</svg>")


HEART = [".#.#.", "#####", "#####", ".###.", "..#.."]
OPEN_FACE = ["....#", "...#.", "#.#..", ".#...", "....."]


# The micro:bit's letters, as columns would scroll them: each a list of 5 rows.
LETTERS = {"h": ["#...", "#...", "###.", "#..#", "#..#"], "i": ["#", ".", "#", "#", "#"],
           "y": ["#..#", "#..#", ".###", "...#", "###."], "o": ["....", ".##.", "#..#", "#..#", ".##."]}


def scrolled(word, step):
    """The micro:bit's 5 by 5 lights with a word scrolling across, step columns in (0: nothing showing yet)."""
    rows = ["....." for _ in range(5)]
    for n, ch in enumerate(word):
        rows = [row + ("." if n else "") + LETTERS[ch][r] for r, row in enumerate(rows)]
    rows = [row + "....." for row in rows]
    return [row[step:step + 5] for row in rows]


RADIO_STEPS = 5 + len(LETTERS["y"][0]) + 1 + len(LETTERS["o"][0]) + 1      # steps to scroll "yo", the longer word, right across and off


def radio_groups(frame=None):
    """frame: None for the still picture (the first letters showing), or the animation's frame: 0 nothing sent yet,
    1 the button pressed and the message on its way, 2 onwards the words scrolling across."""
    p = Pic("Radio groups: you only hear your own group", 470)
    p.add('<rect x="40" y="80" width="440" height="270" rx="16" fill="#e7f5ff" stroke="#74c0fc" stroke-width="2"/>')
    p.add('<rect x="520" y="80" width="440" height="270" rx="16" fill="#fff4e6" stroke="#ffa94d" stroke-width="2"/>')
    p.text(260, 112, "Your pair: your group number", "big")
    p.text(740, 112, "Another pair: a different number", "big")
    step = 5 if frame is None else max(frame - 1, 0)
    sent = frame is None or frame >= 1
    p.microbit(150, 150, "you", "press A: it sends \"hi\"")
    p.microbit(370, 150, "your partner", "\"hi\" scrolls across", face=scrolled("hi", step))
    p.microbit(630, 150, "another pair", "they send \"yo\"")
    p.microbit(850, 150, "another pair", "only they see it", face=scrolled("yo", step))
    if sent:
        p.add(f'<circle cx="108" cy="186" r="10" fill="none" stroke="{BLUE}" stroke-width="3"/>')      # button A, pressed
        p.add(f'<circle cx="588" cy="186" r="10" fill="none" stroke="{ORANGE}" stroke-width="3"/>')
        p.arrow(215, 190, 305, 190, BLUE, wave=True)
        p.text(260, 166, '"hi"', "name", fill=BLUE)
        p.arrow(695, 190, 785, 190, ORANGE, wave=True)
        p.text(740, 166, '"yo"', "name", fill=ORANGE)
    p.notes(400, ["Radio goes everywhere in the room, but a micro:bit only listens to messages in its own group.",
                  "So every pair needs its own group number, or you'll fill other people's screens."])
    return p


def echo():
    p = Pic("How the distance sensor measures: an echo", 430)
    p.sensor(190, 130)
    p.hand(760, 110)
    p.arrow(270, 150, 720, 150, BLUE, wave=True)
    p.bubble(495, 125, "ping!", BLUE)
    p.arrow(720, 200, 270, 200, PURPLE, wave=True)
    p.bubble(495, 245, "echo", PURPLE)
    p.notes(330, ["1. The sensor clicks out a sound too high for you to hear (ultrasound), and starts a timer.",
                  "2. The sound bounces off your hand and comes back: the echo. The sensor stops the timer.",
                  "3. Twice as long means twice as far. That's how bats, parking sensors and robots measure."])
    return p


def record_replay():
    p = Pic("Record and replay: the remote has no secret", 560)
    p.text(80, 100, "1. Record", "big", text_anchor="start")
    p.remote(160, 130, "the light strip's remote", "you press ON")
    p.arrow(200, 170, 450, 170, RED, wave=True)
    p.bubble(325, 145, "0x00F7C03F", RED)
    p.microbit(520, 130, "your micro:bit", "the receiver hears it,\nand remembers it")
    p.text(80, 330, "2. Replay", "big", text_anchor="start")
    p.microbit(240, 360, "your micro:bit", "its infrared LED\nplays it back")
    p.arrow(305, 400, 560, 400, RED, wave=True)
    p.bubble(432, 375, "0x00F7C03F", RED)
    p.light_strip(780, 370, "your light strip", "it switches on: it can't tell\nthe copy from the real remote")
    return p


def replay_attack():
    p = Pic("Hijack the robot: a replay attack", 560)
    p.microbit(140, 110, "the robot's remote", "tilted forwards")
    p.robot(840, 200, name="the robot", sub="drives off again", left=60, right=60)
    p.arrow(205, 150, 760, 150, BLUE, wave=True)
    p.bubble(480, 125, "F", BLUE)
    p.person(480, 200, "Eve, the spy", PURPLE, "hears it, and copies it")
    p.arrow(480, 160, 480, 195, PURPLE, dash="4 6", width=3)
    p.arrow(535, 270, 765, 230, PURPLE, wave=True)
    p.bubble(640, 300, "F", PURPLE)
    p.notes(440, ["The robot can't tell who sent \"F\": it does what any message says. Eve doesn't need a remote of her own.",
                  "Real car keys and garage doors had exactly this problem."])
    return p


def rolling_code():
    p = Pic("A rolling code: every message is new, so a copy is no use", 540)
    p.microbit(130, 110, "the remote", "counts its messages")
    p.robot(850, 190, name="the robot", sub="remembers the last one")
    for i, (t, y) in enumerate((("F1", 120), ("F2", 160), ("F3", 200))):
        p.arrow(195, y, 780, y, BLUE, width=3)
        p.bubble(330 + i * 140, y - 6, t, BLUE)
    p.person(480, 270, "Eve", PURPLE, "replays F2")
    p.arrow(530, 330, 780, 330, PURPLE, wave=True)
    p.bubble(660, 305, "F2", PURPLE)
    p.text(850, 372, "F2? Used already:", "sub")
    p.text(850, 400, "Stays put!", "big ok")
    p.notes(470, ["The robot only obeys a number bigger than the last one it heard. Car keys work like this."])
    return p


def alice_bob_eve():
    p = Pic("Alice, Bob and Eve: a scrambled message", 500)
    p.person(120, 100, "Alice", "#e64980", "key: shift 3")
    p.person(880, 100, "Bob", "#1c7ed6", "key: shift 3")
    p.bubble(120, 290, "MEET AT THE DOOR", "#e64980")
    p.arrow(180, 150, 820, 150, GREY, wave=True)
    p.bubble(500, 125, "PHHW DW WKH GRRU", "#333", "#f1f3f5")
    p.bubble(880, 290, "MEET AT THE DOOR", "#1c7ed6")
    p.person(500, 200, "Eve", PURPLE, "hears it, but has no key")
    p.text(500, 380, "PHHW DW WKH GRRU ???", "msg", fill=PURPLE)
    p.notes(430, ["Alice moves every letter 3 along the alphabet (M → P), and Bob moves them 3 back.",
                  "Only someone who knows the key can read it. (But Eve could try all 25 shifts...)"])
    return p


def end_to_end():
    p = Pic("End-to-end encryption: what the servers in the middle see", 600)
    for row, (y, label, seen, colour) in enumerate(((100, "Without it", "MEET AT 4", "#b00"),
                                                    (330, "With end-to-end encryption", "x7#Qp!9&", "#1a7f37"))):
        p.text(60, y, label, "big", text_anchor="start")
        p.phone(130, y + 30, "Alice's phone", screen="MEET AT 4")
        p.server(500, y + 40, "the company's servers")
        p.phone(870, y + 30, "Bob's phone", screen="MEET AT 4")
        p.arrow(170, y + 85, 440, y + 85, GREY, width=3)
        p.arrow(560, y + 85, 830, y + 85, GREY, width=3)
        p.text(500, y + 20, "can read: " + seen, "msg", fill=colour)
    p.notes(565, ["Only the two phones at the ends have the key, so nobody in the middle can read it: not the company, not a hacker."])
    return p


def paint():
    p = Pic("The paint trick: a shared secret, while Eve watches", 700)
    # Alice's side, Eve in the middle, Bob's side
    p.text(180, 90, "Alice", "big")
    p.text(820, 90, "Bob", "big")
    p.text(500, 90, "Eve sees", "big")
    p.blob(500, 140, "yellow", "yellow (everyone knows it)")
    p.blob(130, 220, "yellow"); p.text(180, 226, "+", "big"); p.blob(230, 220, "red", "her secret red")
    p.blob(870, 220, "yellow"); p.text(820, 226, "+", "big"); p.blob(770, 220, "blue", "his secret blue")
    p.blob(180, 340, "orange", "orange")
    p.blob(820, 340, "green", "green")
    p.arrow(230, 340, 770, 395, ORANGE, width=3)
    p.arrow(770, 340, 230, 395, GREEN, width=3)
    p.blob(450, 300, "orange", r=18); p.blob(550, 300, "green", r=18)
    p.text(500, 340, "orange and green go past")
    p.blob(130, 470, "green"); p.text(180, 476, "+", "big"); p.blob(230, 470, "red")
    p.blob(870, 470, "orange"); p.text(820, 476, "+", "big"); p.blob(770, 470, "blue")
    p.blob(180, 560, "brown", "brown!")
    p.blob(820, 560, "brown", "brown!")
    p.text(500, 480, "Eve has yellow, orange and green,", "sub")
    p.text(500, 502, "but she can't unmix paint:", "sub")
    p.text(500, 524, "no brown for her.", "sub")
    p.notes(665, ["Both end up with the same brown (yellow + red + blue), and it never went over the radio."])
    p.height = 700
    return p


DIGITS = {
    "2": [".##..", "#..#.", "..#..", ".#...", "####."],
    "5": ["####.", "#....", "###..", "...#.", "###.."],
    "9": [".##..", "#..#.", ".###.", "...#.", ".##.."],
}
TICK = [".....", "....#", "...#.", "#.#..", ".#..."]
QUESTION = [".###.", "#...#", "..##.", ".....", "..#.."]
TOWER = ["#...#", ".#.#.", "..#..", "..#..", ".###."]  # the beacon's radio tower, sending a wave (w6_beacon.md)


def treasure_hunt():
    p = Pic("The treasure hunt: the closer you get, the stronger the signal", 430)
    p.add('<rect x="770" y="80" width="190" height="230" rx="16" fill="#fff4e6" stroke="#ffa94d" stroke-width="2"/>')
    p.microbit(865, 130, "the beacon", "hidden, beeping\nby radio", face=TOWER)
    for r in (100, 140):
        p.add(f'<path d="M{865 - r * 1.1},{173 - r * 0.8} A{r * 1.4},{r * 1.4} 0 0 0 {865 - r * 1.1},{173 + r * 0.8}" '
              f'fill="none" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="6 8" opacity="0.7"/>')
    for x, d, name, sub in ((120, "2", "far away", "weak signal"), (330, "5", "closer", ""), (560, "9", "right here!", "strong signal")):
        p.microbit(x, 130, name, sub or None, face=DIGITS[d])
    p.arrow(185, 173, 265, 173, BLUE, width=5)
    p.arrow(395, 173, 495, 173, BLUE, width=5)
    p.notes(370, ["Your detector shows how strong the beacon's signal is, from 0 to 9. Walk around:",
                  "if the number goes up, you're getting warmer. If it goes down, turn round."])
    return p


def what_conducts():
    p = Pic("What conducts? Test it with two crocodile clips", 430)
    p.microbit(200, 100, face=TICK)
    p.text(300, 130, "your micro:bit:", "name", text_anchor="start")
    p.text(300, 154, "on pin P1 pressed, show a tick", "sub", text_anchor="start")
    # Two leads, from pin 1 and GND on the micro:bit's bottom edge, to the thing being tested.
    p.add(f'<path d="M172,186 C172,300 420,300 552,262" fill="none" stroke="{RED}" stroke-width="5"/>')
    p.add('<path d="M240,186 C240,250 470,250 632,240" fill="none" stroke="#222" stroke-width="5"/>')
    p.text(132, 250, "pin 1", "name", fill=RED)
    p.text(300, 206, "GND", "name")
    p.add('<rect x="540" y="200" width="120" height="70" rx="14" fill="#ced4da" stroke="#495057" stroke-width="2"/>')
    p.text(600, 244, "?", "big")
    p.text(760, 222, "a spoon? a coin?", "sub")
    p.text(760, 244, "foil? a leaf? a ruler?", "sub")
    p.text(760, 266, "paper? a pencil line?", "sub")
    p.notes(370, ["Clip both onto the same thing (without touching the metal yourself). Guess first, then test:",
                  "a tick means electricity got through it, so it conducts."])
    return p


def pressure_pad():
    p = Pic("A pressure pad: two foils that touch when you press", 470)
    card, foil, gap = "#c8a26b", "#ced4da", "#f1e3c8"
    def pad(x, pressed):
        top = 150 if not pressed else 166
        p.add(f'<rect x="{x}" y="{top - 22}" width="300" height="20" rx="4" fill="{card}" stroke="#7a5c2e" stroke-width="2"/>')
        p.add(f'<rect x="{x}" y="{top - 2}" width="300" height="8" fill="{foil}" stroke="#868e96" stroke-width="1.5"/>')
        for sx in (x, x + 276):                                   # the spacers, at the edges
            p.add(f'<rect x="{sx}" y="{top + 6}" width="24" height="{30 - (top - 150)}" fill="{gap}" stroke="#7a5c2e" stroke-width="1.5"/>')
        p.add(f'<rect x="{x}" y="186" width="300" height="8" fill="{foil}" stroke="#868e96" stroke-width="1.5"/>')
        p.add(f'<rect x="{x}" y="194" width="300" height="20" rx="4" fill="{card}" stroke="#7a5c2e" stroke-width="2"/>')
        if pressed:   # the middle of the top layer bent down onto the bottom foil
            p.add(f'<path d="M{x + 40},{top + 6} Q{x + 150},{top + 40} {x + 260},{top + 6}" fill="{foil}" stroke="#868e96" stroke-width="1.5"/>')
            p.arrow(x + 150, 70, x + 150, top - 30)
            p.text(x + 172, 96, "press", "name", text_anchor="start")
    pad(60, False)
    pad(560, True)
    p.text(210, 282, "Not pressed: the spacers keep the foils apart", "sub")
    p.text(710, 282, "Pressed: the foils touch", "sub")
    p.text(40, 112, "card, foil underneath", "sub", text_anchor="start")
    p.text(40, 238, "foil, card underneath", "sub", text_anchor="start")
    p.text(380, 175, "spacer", "sub", text_anchor="start")
    p.text(710, 316, "pin 1 joins GND: on pin P1 pressed!", "name", fill=RED)
    p.notes(380, ["Clip pin 1 to one foil and GND to the other. Pressing the pad joins them,",
                  "like touching the two clips together: your code's on pin P1 pressed runs."])
    return p


CROSS = ["#...#", ".#.#.", "..#..", ".#.#.", "#...#"]
SKULL = [".###.", "#.#.#", "#####", ".###.", ".###."]


def door_alarm():
    p = Pic("A door alarm: open the lid, and your partner's micro:bit sounds the siren", 470)
    # The box from the side, its lid swung open on its hinge (back left): the magnet, on the lid's far end, has
    # moved away from the sensor on the box's front edge. A dashed arc shows where the lid shuts.
    p.add('<rect x="60" y="200" width="200" height="110" rx="6" fill="#c8a26b" stroke="#7a5c2e" stroke-width="3"/>')
    p.add('<path d="M243,190 A183,183 0 0 0 208,92" fill="none" stroke="#7a5c2e" stroke-width="2" stroke-dasharray="6 6"/>')
    p.add('<g transform="rotate(-36 60 200)"><rect x="60" y="186" width="200" height="14" rx="4" fill="#d9b97f" '
          'stroke="#7a5c2e" stroke-width="3"/><rect x="218" y="200" width="34" height="16" rx="3" fill="#f8f9fa" '
          'stroke="#495057" stroke-width="2"/></g>')                                                    # the lid, and its magnet
    p.add('<circle cx="60" cy="200" r="5" fill="#7a5c2e"/>')                                              # the hinge
    p.add('<rect x="222" y="202" width="34" height="18" rx="3" fill="#f8f9fa" stroke="#495057" stroke-width="2"/>')   # the sensor
    p.text(262, 96, "magnet, on the lid", "sub", text_anchor="start")
    p.text(160, 342, "sensor, on the box", "sub")
    # Its two wires, to pin 2 and GND.
    p.add(f'<path d="M239,220 C239,270 380,275 425,236" fill="none" stroke="{RED}" stroke-width="4"/>')
    p.add('<path d="M246,220 C256,260 400,265 442,236" fill="none" stroke="#222" stroke-width="4"/>')
    p.text(330, 300, "pin 2 and GND", "sub")
    p.microbit(440, 150, "you", "the lid opened: a cross", face=CROSS)
    p.arrow(505, 190, 655, 190, BLUE, wave=True)
    p.text(580, 160, '"OPEN"', "name", fill=BLUE)
    p.microbit(720, 150, "your partner", "a skull and a siren!", face=SKULL)
    p.text(820, 160, "\u266a \u266b \u266a", "big", text_anchor="start")
    p.notes(380, ["Lid shut: the magnet's next to the sensor, so its switch joins pin 2 to GND (on pin P2 pressed).",
                  "Lid open: the magnet moves away, the switch opens (on pin P2 released), and the alarm goes off."])
    return p


def clip(p, x, y, colour, flip=False):
    """A crocodile clip's metal jaws, their tip at (x, y), pointing right (or left, flipped)."""
    d = -1 if flip else 1
    p.add(f'<path d="M{x},{y} L{x - 34 * d},{y - 9} L{x - 34 * d},{y + 9} Z" fill="#adb5bd" stroke="#495057" stroke-width="1.5"/>')
    p.add(f'<rect x="{min(x - 34 * d, x - 62 * d)}" y="{y - 8}" width="28" height="16" rx="5" fill="{colour}"/>')


def touch_sensor():
    p = Pic("A touch sensor: three ways to join pin 1 to GND", 470)
    def panel(x, title, sub):
        p.microbit(x, 90)
        p.text(x - 76, 204, "pin 1", "sub", fill=RED)
        p.text(x + 84, 204, "GND", "sub")
        p.text(x, 372, title, "name")
        p.text(x, 394, sub)
    def leads(x, x1, y1, x2, y2):
        p.add(f'<path d="M{x - 28},176 C{x - 28},230 {x1 - 60},{y1} {x1 - 60},{y1}" fill="none" stroke="{RED}" stroke-width="5"/>')
        p.add(f'<path d="M{x + 40},176 C{x + 40},230 {x2 + 60},{y2} {x2 + 60},{y2}" fill="none" stroke="#222" stroke-width="5"/>')
        clip(p, x1, y1, RED)
        clip(p, x2, y2, "#222", flip=True)
    # 1: the two clips' metal touching
    panel(170, "1. Clip to clip", "touch the metal together")
    leads(170, 168, 290, 172, 290)
    # 2: a finger on each clip: the current goes through you
    panel(500, "2. Through you", "a finger on each clip")
    leads(500, 462, 290, 538, 290)
    p.add('<path d="M462,290 Q500,330 538,290" fill="none" stroke="#f1c27d" stroke-width="16" stroke-linecap="round"/>')
    p.text(500, 336, "you!", "sub")
    # 3: fruit on pin 1, and you holding GND
    panel(830, "At home: through fruit", "hold the GND clip, tap the banana")
    leads(830, 770, 290, 900, 290)
    p.add('<path d="M764,276 Q812,338 872,290 Q822,312 782,270 Z" fill="#ffd43b" stroke="#b08900" stroke-width="2"/>')
    p.notes(430, ["Each one joins pin 1 to GND, so on pin P1 pressed runs. A tiny current, far too small to feel."])
    return p


def foil_sensor():
    p = Pic("A pressure pad made of foil: pressed, the foils touch", 500)
    card, foil = "#c8a26b", "#ced4da"
    def pad(x, pressed):
        # from the side: card folded in half, the fold on the left, foil inside each half
        p.add(f'<rect x="{x}" y="290" width="210" height="12" rx="3" fill="{card}" stroke="#7a5c2e" stroke-width="2"/>')
        p.add(f'<rect x="{x + 40}" y="284" width="170" height="6" fill="{foil}" stroke="#868e96" stroke-width="1.5"/>')
        top = (f'<rect x="{x}" y="266" width="210" height="12" rx="3" fill="{card}" stroke="#7a5c2e" stroke-width="2"/>'
               f'<rect x="{x + 40}" y="278" width="170" height="6" fill="{foil}" stroke="#868e96" stroke-width="1.5"/>')
        p.add(top if pressed else f'<g transform="rotate(-20 {x} 290)">{top}</g>')
        # the leads: pin 2 to the top foil, GND to the bottom one
        lx, ly = (x + 210, 281) if pressed else (x + 201, 210)
        p.add(f'<path d="M{lx},{ly} C{lx + 60},{ly} {lx + 40},326 {x + 300},326 S{x + 356},326 {x + 356},246" fill="none" stroke="{RED}" stroke-width="4"/>')
        p.add(f'<path d="M{x + 210},287 C{x + 250},370 {x + 390},380 {x + 390},246" fill="none" stroke="#222" stroke-width="4"/>')
        if pressed:
            p.arrow(x + 120, 190, x + 120, 258)
            p.text(x + 140, 214, "press", "name", text_anchor="start")
    pad(40, False)
    p.microbit(390, 160, face=CROSS)
    p.text(200, 388, "Not pressed: the fold holds the foils apart", "name")
    p.text(200, 410, "pin 2 (red) and GND (black) aren't joined: a cross")
    pad(540, True)
    p.microbit(890, 160, face=TICK)
    p.text(700, 388, "Pressed: the two foils touch", "name")
    p.text(700, 410, "on pin P2 pressed: a tick")
    p.notes(452, ["Card folded in half, foil taped inside each half, and a crocodile clip on each foil.",
                  "The door sensor goes off when its circuit breaks. Your pad goes off when its circuit joins."])
    return p


GATE_BOOK = ["Yes", "No", "Meet at the gate", "Watch the gate", "Hide it by the gate", "Run!"]


def book(p, x, y, phrases, lit=(), title="the codebook", first=0, colour=BLUE, w=220):
    """A codebook: a numbered list of phrases, the rows in `lit` picked out. Returns the y of each row's middle."""
    h = 30 + 24 * len(phrases)
    p.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fffdf5" stroke="#b08968" stroke-width="2"/>')
    p.text(x + w / 2, y + 20, title, "name")
    ys = {}
    for i, phrase in enumerate(phrases):
        n, ry = first + i, y + 30 + 24 * i
        if n in lit:
            p.add(f'<rect x="{x + 5}" y="{ry}" width="{w - 10}" height="22" rx="4" fill="{colour}" opacity="0.22"/>')
        p.text(x + 24, ry + 16, str(n), "msg", fill=colour if n in lit else "#555")
        p.text(x + 42, ry + 16, phrase, "sub", text_anchor="start", fill="#222" if n in lit else "#777")
        ys[n] = ry + 11
    return ys


TWO = ["###..", "...#.", ".##..", "#....", "####."]     # a 2 on the micro:bit's lights
CODEBOOK_FRAMES = 9


def codebook_idea(frame=None):
    """frame: None for the still picture (everything showing), or the animation's frame: 0 before anything's sent,
    1 Alice picks 2, 2 to 5 the 2 crossing (Eve hears it from 4), 6 it arrives, 7 Bob looks it up, 8 the phrase."""
    f = CODEBOOK_FRAMES if frame is None else frame
    p = Pic("A codebook: shared before the mission, secret after", 610)
    book(p, 30, 100, GATE_BOOK, lit=(2,) if f >= 1 else (), title="Alice's copy")
    book(p, 750, 100, GATE_BOOK, lit=(2,) if f >= 7 else (), title="Bob's copy")
    # the story's first half: they each took a copy before they set off
    brown = "#8a6240"
    p.text(500, 112, "Before the mission:", "name", fill=brown)
    p.text(500, 136, "one codebook, a copy each", "sub", fill=brown)
    p.arrow(385, 107, 262, 107, brown, width=3)
    p.arrow(615, 107, 738, 107, brown, width=3)
    p.text(500, 176, "On the mission:", "name", fill=BLUE)
    p.microbit(340, 190, "Alice (you)", 'wants to say "Meet at the gate"' if f < 1 else "picks 2, and sends it",
               face=TWO if f >= 1 else None)
    p.microbit(660, 190, "Bob (your partner)", "waiting for a message" if f < 6 else "gets a 2" if f < 7 else "looks up number 2",
               face=TWO if f >= 6 else None)
    if f >= 2:
        p.arrow(405, 230, 595, 230, BLUE, wave=True)
    if 2 <= f <= 5 or frame is None:                        # the 2 crossing; in the still picture, half way
        p.bubble(500 if frame is None else 425 + (f - 2) * 50, 204, "2", BLUE)
    if f >= 8:
        p.text(660, 346, '"Meet at the gate"', "name", fill=BLUE)
    p.person(500, 350, "Eve, listening in", PURPLE,
             "never saw the codebook" if f < 4 else 'never saw the codebook. She hears "2". Two what? Two elephants?')
    if f >= 4:
        p.arrow(500, 260, 500, 342, PURPLE, dash="4 6", width=3)
    p.notes(536, ["Before their missions, Alice and Bob agreed a codebook: a list of secret phrases, each with a number.",
                  "Now they're far apart, Alice sends only the number. Without the codebook, it means nothing to Eve."])
    return p


LIBRARY_BOOK = ["Yes", "No", "Meet at the library", "Watch the library", "Hide it by the library", "Run!", "All clear", "Help!",
                "Tonight", "Trust nobody"]


def message_idea():
    p = Pic("A whole message: a list of numbers, sent one at a time", 470)
    p.text(170, 110, "message = [2, 8, 9]", "msg")
    p.microbit(170, 140, "Alice", "a loop sends each number")
    p.microbit(520, 140, "Bob", "looks each one up")
    p.arrow(235, 180, 455, 180, BLUE, wave=True)
    for i, n in enumerate((9, 8, 2)):
        p.bubble(285 + i * 60, 150, str(n), BLUE)
    p.text(345, 222, "2 first, then 8, then 9", "sub")
    ys = book(p, 690, 84, LIBRARY_BOOK, lit=(2, 8, 9), title="the codebook", w=270)
    for i, (n, phrase) in enumerate(((2, "Meet at the library"), (8, "Tonight"), (9, "Trust nobody"))):
        p.text(345, 300 + i * 28, f'{i + 1}.  "{phrase}"', "name", fill=BLUE)
    p.notes(410, ["One number is one phrase. A message is a list of numbers, and a loop sends them in order.",
                  "Three numbers or thirty: the loop is the same two lines."])
    return p


def cipher_idea():
    p = Pic("Eve has stolen the codebook! So Alice and Bob add a secret key", 700)
    p.microbit(170, 150, "Alice", "key 3")
    p.microbit(830, 150, "Bob", "key 3")
    p.text(170, 126, "2, 8, 9  add 3", "msg", fill=BLUE)
    p.text(830, 126, "take away 3:  2, 8, 9", "msg", fill=BLUE)
    p.arrow(235, 190, 765, 190, BLUE, wave=True)
    p.bubble(500, 160, "5, 11, 12", BLUE)
    p.text(170, 314, "her message is numbers 2, 8, 9", "sub")
    for i, phrase in enumerate(("Meet at the library", "Tonight", "Trust nobody")):
        p.text(830, 316 + i * 24, f'"{phrase}"', "name", fill=GREEN)
    p.person(500, 310, "Eve, with the stolen codebook", RED, "hears 5, 11, 12, and looks them up")
    p.arrow(500, 220, 500, 302, RED, dash="4 6", width=3)
    # what each wrong guess gives her: the words in dark red, so they read as the wrong answer (Bob's are green)
    for i, (tries, words) in enumerate((("first, the numbers as they are, 5, 11, 12", '"Run!", undefined, undefined'),
                                         ("then she guesses a key, 5, and takes it away, 0, 6, 7", '"Yes", "All clear", "Help!"'))):
        p.add(f'<text x="500" y="{486 + i * 28}" class="sub" style="fill:#222">{tries}:  '
              f'<tspan style="fill:#a61e1e;font-weight:700;font-size:16px">{escape(words)}</tspan></text>')
    p.text(500, 546, "nonsense!", "big", fill=RED)
    p.text(500, 572, "(undefined: the codebook stops at 9, so there's nothing at 11 or 12)", "sub")
    p.notes(610, ["The key is a number only Alice and Bob know: add it before you send, take it away after.",
                  "If they think Eve has worked it out, they agree a new key. The codebook can stay the same.",
                  "It's Julius Caesar's cipher: he moved every letter 3 along the alphabet."])
    return p


def double_cipher():
    p = Pic("A double cipher: one message, two ways to read it", 560)
    p.add('<rect x="380" y="76" width="240" height="64" rx="12" fill="#e7f5ff" stroke="#74c0fc" stroke-width="2"/>')
    p.text(500, 100, "on the radio", "sub")
    p.text(500, 126, "8, 11, 12", "big", fill=BLUE)
    for x, colour, fill, edge, title, sums, phrases, who in (
            (250, GREEN, "#ebfbee", "#8ce99a", "the real key: take away 3", "5, 8, 9",
             ("Meet at the library", "Tonight", "Come alone"), "what Bob reads"),
            (750, ORANGE, "#fff4e6", "#ffc078", "the fake key: take away 8", "0, 3, 4",
             ("Meet at the park", "Tomorrow", "Bring a friend"), "what Eve reads, with the key Alice gave up")):
        p.arrow(500 + (x - 500) * 0.3, 146, x, 196, colour, width=3)
        p.add(f'<rect x="{x - 200}" y="200" width="400" height="200" rx="12" fill="{fill}" stroke="{edge}" stroke-width="2"/>')
        p.text(x, 228, title, "name", fill=colour)
        p.text(x, 258, sums, "big")
        for i, phrase in enumerate(phrases):
            p.text(x, 292 + i * 28, f'"{phrase}"', "name")
        p.text(x, 384, who, "sub")
    p.text(500, 440, "in the codebook, every real phrase has a fake twin 5 places before it, so the fake key is the real key add 5", "sub")
    p.notes(486, ["The same three numbers on the radio, and two messages that both make sense: only the place, the time and who comes differ.",
                  "Caught, Alice gives up the fake key, and Eve turns up at the wrong place on the wrong day."])
    return p


def caesar_shift():
    p = Pic("Caesar's cipher, key 3: every letter moves 3 along", 450)
    abc = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    w, x0 = 34, 58
    for row, (y, label, fill) in enumerate(((110, "your letter", "#e7f5ff"), (200, "what's sent", "#fff4e6"))):
        p.text(x0, y - 12 if row == 0 else y + 62, label, "sub", text_anchor="start")
        for i in range(26):
            letter = abc[(i + 3 * row) % 26]
            wrapped = row == 1 and i >= 23
            p.add(f'<rect x="{x0 + i * w}" y="{y}" width="{w - 4}" height="40" rx="5" fill="{"#ffe3e3" if wrapped else fill}" stroke="#adb5bd" stroke-width="1.5"/>')
            p.text(x0 + i * w + (w - 4) / 2, y + 28, letter, "name")
    for i in (0, 1, 25):
        cx = x0 + i * w + (w - 4) / 2
        p.arrow(cx, 154, cx, 194, BLUE, width=3)
    p.text(500, 316, "RIVER  \u2192  ULYHU", "big")
    p.notes(366, ["A becomes D, B becomes E... and at the end, X, Y and Z wrap round to A, B and C (in red).",
                  "To read it, move every letter 3 back again."])
    return p


def remote_alarm():
    p = Pic("A remote alarm: one micro:bit senses, the other sounds the alarm", 470)
    # The sensors, on the left: any one of them sets it off.
    p.add('<rect x="40" y="96" width="250" height="214" rx="12" fill="#f8f9fa" stroke="#ced4da" stroke-width="2"/>')
    p.text(165, 122, "a sensor on crocodile clips", "name")
    for i, (t, s) in enumerate((("a door sensor", "goes off when it opens"), ("a foil pressure pad", "goes off when it's pressed"),
                                 ("a touch", "two clips, or your fingers"))):
        y = 160 + i * 52
        p.add(f'<circle cx="68" cy="{y - 5}" r="7" fill="{ORANGE}"/>')
        p.text(86, y, t, "name", text_anchor="start")
        p.text(86, y + 19, s, "sub", text_anchor="start")
    p.add(f'<path d="M290,190 C330,190 340,200 372,200" fill="none" stroke="{RED}" stroke-width="4"/>')
    p.add('<path d="M290,214 C330,214 340,216 372,216" fill="none" stroke="#222" stroke-width="4"/>')
    p.microbit(430, 150, "the sensor micro:bit", "guards your things", face=CROSS)
    p.arrow(495, 190, 655, 190, BLUE, wave=True)
    p.text(575, 160, '"ALARM"', "name", fill=BLUE)
    p.text(575, 222, "by radio", "sub")
    p.microbit(720, 150, "the alarm micro:bit", "with your partner", face=SKULL)
    p.text(800, 172, "\u266a \u266b \u266a", "big", text_anchor="start")
    # its light strip, flashing red
    p.add('<path d="M775,228 C850,228 890,262 890,318" fill="none" stroke="#333" stroke-width="3"/>')
    p.add('<rect x="590" y="318" width="330" height="26" rx="6" fill="#f1f3f5" stroke="#adb5bd" stroke-width="2"/>')
    for i in range(12):
        cx = 606 + i * 27
        p.add(f'<circle cx="{cx}" cy="331" r="11" fill="#ff3b3b" opacity="0.35"/><circle cx="{cx}" cy="331" r="6" fill="#ff3b3b"/>')
    p.text(950, 336, "red!", "name", fill=RED, text_anchor="start")
    p.notes(400, ["The sensor micro:bit sends a radio message when its sensor goes off.",
                  "The alarm micro:bit, across the room, shows a skull, plays a siren and flashes its light strip."])
    return p


def headphone_plug():
    p = Pic("Sound on crocodile clips: where they go on the plug", 400)
    # The plug, lying flat: the cable on the left, the tip on the right.
    p.add('<rect x="60" y="176" width="150" height="28" rx="10" fill="#343a40"/>')          # cable
    p.add('<rect x="200" y="160" width="130" height="60" rx="8" fill="#495057"/>')         # moulded handle
    metal = "#ced4da"
    p.add(f'<rect x="330" y="172" width="230" height="36" fill="{metal}" stroke="#868e96" stroke-width="2"/>')  # the long part: GND
    p.add('<rect x="560" y="172" width="10" height="36" fill="#111"/>')                    # a black ring
    p.add(f'<rect x="570" y="172" width="60" height="36" fill="{metal}" stroke="#868e96" stroke-width="2"/>')   # the next part along
    p.add('<rect x="630" y="172" width="10" height="36" fill="#111"/>')                    # a black ring
    p.add(f'<path d="M640,172 L690,172 Q722,190 690,208 L640,208 Z" fill="{metal}" stroke="#868e96" stroke-width="2"/>')  # the tip
    # The two leads, from above.
    p.add(f'<path d="M680,80 C680,120 680,140 680,168" fill="none" stroke="{RED}" stroke-width="5"/>')
    p.add('<path d="M420,80 C420,120 420,140 420,168" fill="none" stroke="#222" stroke-width="5"/>')
    p.text(680, 70, "from pin 0", "name", fill=RED)
    p.text(420, 70, "from GND", "name")
    p.text(690, 250, "the tip", "sub")
    p.text(445, 250, "the long part nearest the cable", "sub")
    p.text(600, 284, "black rings split the metal into parts", "sub")
    p.text(130, 240, "cable", "sub")
    p.notes(330, ["Very quiet? Move the GND clip to the next part along, towards the tip",
                  "(headphones with a microphone have one more part)."])
    return p


def blocks_to_python():
    """The dice in Blocks and in Python, side by side: on shake's two jobs, when (orange) and what to do (green), in plain
    words (no "run" or "call": Blocks students don't know them yet), with Python's order the other way round."""
    INPUT, BASIC, MATH = "#c724b1", "#1e90ff", "#8a2be2"      # MakeCode's Input, Basic and Math drawers
    EDGE = {INPUT: "#a01d8f", BASIC: "#1874d1", MATH: "#6f22b8"}   # each block's darker edge, as MakeCode draws them
    WHEN, WHAT = ORANGE, GREEN
    p = Pic("One block, two jobs", 480, width=1200)   # wider: the labels sit between the blocks and the Python
    p.text(p.width / 2, 74, "on shake says when, and what to do. Python writes them the other way round.", "sub",
           font_size="17px")
    p.add('<defs><filter id="shadow" x="-10%" y="-10%" width="120%" height="140%">'
          '<feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#000" flood-opacity="0.15"/></filter></defs>')

    def card(x, w, label):
        p.add(f'<rect x="{x}" y="100" width="{w}" height="220" rx="18" fill="#f8f9fb" stroke="#e3e6ea" stroke-width="1.5"/>')
        p.text(x + 24, 128, label, "sub", text_anchor="start", font_size="13px", font_weight="700", letter_spacing="2px",
               fill="#868e96")

    def pill(x, y, w, t, colour):
        p.add(f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="15" fill="{colour}" filter="url(#shadow)"/>')
        p.text(x + w / 2, y + 21, t, "name", fill="#fff", font_size="16px")

    # Blocks, on the left: on shake (its top, the arm down its left, its bottom) with show number inside it.
    card(30, 440, "BLOCKS")
    p.add(f'<g filter="url(#shadow)" stroke-linejoin="round">'
          f'<path d="M60,162 Q60,150 72,150 L318,150 Q330,150 330,162 L330,198 L132,198 L126,204 L108,204 L102,198 '
          f'L86,198 L86,252 L228,252 Q240,252 240,264 L240,268 Q240,280 228,280 L72,280 Q60,280 60,268 Z" '
          f'fill="{INPUT}" stroke="{EDGE[INPUT]}" stroke-width="1.5"/>'
          f'<path d="M86,198 L102,198 L108,204 L126,204 L132,198 L438,198 Q446,198 446,206 L446,244 Q446,252 438,252 '
          f'L132,252 L126,258 L108,258 L102,252 L86,252 Z" fill="{BASIC}" stroke="{EDGE[BASIC]}" stroke-width="1.5"/>'
          f'<rect x="216" y="206" width="222" height="38" rx="19" fill="{MATH}" stroke="{EDGE[MATH]}" stroke-width="1.5"/>'
          f'</g>')
    p.add('<rect x="110" y="160" width="96" height="28" rx="14" fill="#fff"/>')
    p.text(78, 180, "on", "name", fill="#fff", text_anchor="start")
    p.text(158, 180, "shake ▾", "name", fill=INPUT)
    p.text(102, 231, "show number", "name", fill="#fff", text_anchor="start")
    p.text(327, 231, "pick random 1 to 6", "name", fill="#fff")

    # Python, on the right: an editor, with the what (green) first and the when (orange) last.
    card(690, 480, "PYTHON")
    p.add('<rect x="704" y="146" width="452" height="156" rx="10" fill="#fff" stroke="#e3e6ea" stroke-width="1.5"/>')
    p.add(f'<rect x="705" y="158" width="450" height="72" fill="{WHAT}" opacity="0.12"/>'
          f'<rect x="705" y="158" width="5" height="72" fill="{WHAT}"/>')
    p.add(f'<rect x="705" y="244" width="450" height="42" fill="{WHEN}" opacity="0.14"/>'
          f'<rect x="705" y="244" width="5" height="42" fill="{WHEN}"/>')
    mono = 'class="msg" style="text-anchor:start;font-size:14.5px;font-weight:600" xml:space="preserve"'
    def line(n, y, parts, indent=0):
        p.text(728, y, str(n), "sub", font_family="Consolas, Menlo, monospace", font_size="13px", fill="#adb5bd")
        spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in parts)
        p.add(f'<text x="{746 + indent * 35}" y="{y}" {mono}>{spans}</text>')
    DARK, KEY, NUM = "#24292f", "#0b5cd5", "#0a7d3e"
    line(1, 187, [("def", KEY), (" on_gesture_shake():", DARK)])
    line(2, 215, [("basic.show_number(randint(", DARK), ("1", NUM), (", ", DARK), ("6", NUM), ("))", DARK)], indent=1)
    line(3, 270, [("input.on_gesture(Gesture.SHAKE, on_gesture_shake)", DARK)])

    # Between them, each job's label, with an arrow both ways: to its part of the block (when to shake, what to do to
    # show number), and to its lines of Python. The Python arrows cross: Python has them the other way round.
    heads = set()
    def arrow(d, colour):
        mid = colour.lstrip("#")
        if mid not in heads:
            heads.add(mid)
            p.add(f'<defs><marker id="head{mid}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" '
                  f'orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="{colour}"/></marker></defs>')
        p.add(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/>')
        p.add(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="4" stroke-linecap="round" marker-end="url(#head{mid})"/>')
    arrow("M540,174 L216,174", WHEN)                          # to shake
    arrow("M520,281 C486,281 490,225 454,225", WHAT)           # to show number
    arrow("M640,281 C676,281 666,194 698,194", WHAT)           # to the def
    arrow("M620,174 C664,174 656,265 698,265", WHEN)           # to the when line
    pill(540, 159, 80, "when", WHEN)
    pill(520, 266, 120, "what to do", WHAT)

    # What each job means, in plain words.
    def explain(y, w, label, colour, lines):
        pill(40, y - 21, w, label, colour)
        for k, t in enumerate(lines):
            p.text(40 + w + 18, y + k * 26, t, "note", font_size="17px")
    explain(370, 120, "what to do", WHAT, ["Show a random number. Python puts this first, and def gives these steps",
                                           "a name: on_gesture_shake."])
    explain(436, 120, "when", WHEN, ["When it's shaken, do the on_gesture_shake steps. Python puts this last."])
    return p


def python_keys():
    """A UK keyboard's two ends, with the keys for typing Python lit up: indents, and the symbols that need Shift."""
    p = Pic("The keys for typing Python", 560)
    U = 50                                                     # one key's width

    def key(x, y, w, label, lit=None, top=None):
        fill, stroke, colour = ("#fff", "#adb5bd", "#555") if not lit else ("#fff4e6", lit, lit)
        p.add(f'<rect x="{x}" y="{y}" width="{w - 6}" height="{U - 6}" rx="7" fill="{fill}" stroke="{stroke}" '
              f'stroke-width="{4 if lit else 2}"/>')
        if top:      # the Shift symbol, above the key's own one
            p.text(x + (w - 6) / 2, y + 21, top, "name", fill=colour, font_size="23px")
            p.text(x + (w - 6) / 2, y + 38, label, "sub", fill="#555", font_size="14px")
        else:
            p.text(x + (w - 6) / 2, y + 29, label, "name" if lit else "sub", fill=colour, font_size="16px")

    x0, y0 = 30, 80
    # The left end.
    key(x0, y0, U, "`")
    key(x0 + U, y0, U, "1", top="!")
    key(x0 + 2 * U, y0, U, "2", RED, top='"')
    key(x0 + 3 * U, y0, U, "3", top="£")
    key(x0, y0 + U, U * 1.5, "Tab ⇥", ORANGE)
    for i, k in enumerate("QWE"):
        key(x0 + U * 1.5 + i * U, y0 + U, U, k)
    key(x0, y0 + 2 * U, U * 1.8, "Caps Lock")
    for i, k in enumerate("AS"):
        key(x0 + U * 1.8 + i * U, y0 + 2 * U, U, k)
    key(x0, y0 + 3 * U, U * 1.3, "Shift ⇧", BLUE)
    for i, k in enumerate(["\\", "Z", "X"]):
        key(x0 + U * 1.3 + i * U, y0 + 3 * U, U, k)
    p.text(390, y0 + 1.5 * U + 6, "…", "big")
    # The right end.
    x1 = 500
    key(x1, y0, U, "9", RED, top="(")
    key(x1 + U, y0, U, "0", RED, top=")")
    key(x1 + 2 * U, y0, U, "-", RED, top="_")
    key(x1 + 3 * U, y0, U, "=", top="+")
    key(x1 + 4 * U, y0, U * 2.3, "⟵ Backspace", GREEN)
    key(x1 + 0.5 * U, y0 + U, U, "O")
    key(x1 + 1.5 * U, y0 + U, U, "P")
    key(x1 + 2.5 * U, y0 + U, U, "[", top="{")
    key(x1 + 3.5 * U, y0 + U, U, "]", top="}")
    key(x1 + 4.5 * U, y0 + U, U * 1.8, "Enter ↵", PURPLE)
    key(x1 + 0.8 * U, y0 + 2 * U, U, "L")
    key(x1 + 1.8 * U, y0 + 2 * U, U, ";", RED, top=":")
    key(x1 + 2.8 * U, y0 + 2 * U, U, "'", top="@")
    key(x1 + 3.8 * U, y0 + 2 * U, U, "#", top="~")
    key(x1 + 1.3 * U, y0 + 3 * U, U, ".", top=">")
    key(x1 + 2.3 * U, y0 + 3 * U, U, "/", top="?")
    key(x1 + 3.3 * U, y0 + 3 * U, U * 2.2, "Shift ⇧", BLUE)

    for i, (t, c) in enumerate([("Shift + a red key: the symbol on its top half:  \"  (  )  _  :", RED),
                                ("Tab: push a line in (4 spaces).  Shift + Tab: bring it back out", ORANGE),
                                ("Hold Shift with the other key (either Shift works)", BLUE),
                                ("Backspace, at the start of a line: back out", GREEN),
                                ("Enter, after a line ending in a colon (:), pushes the next line in for you", PURPLE)]):
        p.text(40, 330 + i * 30, t.replace("\\", ""), "note", fill=c, font_weight="600")
    p.notes(500, ["A UK keyboard. On others, the symbols can be on different keys: look at the tops of the keys."])
    return p


def read_the_code():
    p = Pic("Read the code: guess before you run it", 330)
    steps = [("1. Read it", "line by line,", "together"), ("2. Guess", "write down what", "it will show"),
             ("3. Run it", "type it in,", "and try it"), ("4. Check", "right? If not,", "work out why")]
    for i, (big, a, b) in enumerate(steps):
        x = 125 + i * 250
        p.add(f'<rect x="{x - 95}" y="90" width="190" height="130" rx="16" fill="#e7f5ff" stroke="#74c0fc" stroke-width="2"/>')
        p.text(x, 132, big, "big")
        p.text(x, 168, a, "sub", font_size="16px")
        p.text(x, 190, b, "sub", font_size="16px")
        if i < 3:
            p.arrow(x + 100, 155, x + 150, 155, BLUE)
    p.notes(270, ["Programmers read code much more than they write it. Getting it wrong is how you learn what it really does."])
    return p


def rubber_duck():
    p = Pic("Rubber duck debugging: explain your code, out loud", 400)
    p.person(130, 150, "you", BLUE)
    # A duck: body, head, beak, eye.
    p.add('<ellipse cx="800" cy="245" rx="70" ry="45" fill="#ffd43b" stroke="#e6a700" stroke-width="2"/>')
    p.add('<circle cx="850" cy="190" r="34" fill="#ffd43b" stroke="#e6a700" stroke-width="2"/>')
    p.add('<path d="M880,186 L920,196 L880,206 Z" fill="#fd7e14"/><circle cx="860" cy="180" r="5" fill="#222"/>')
    p.text(800, 322, "the duck", "name")
    p.text(800, 344, "(or a toy, or a friend)", "sub")
    p.bubble(450, 120, "Line 3 adds 1 to the score...", BLUE)
    p.bubble(450, 175, "...but it's outside the def. Bug!", GREEN)
    p.notes(372, ["Halfway through explaining what each line does, you often spot the bug yourself."])
    return p


def data_log():
    p = Pic("Log data like a scientist: no laptop needed", 440)
    p.microbit(150, 110, "your micro:bit", "on its battery pack,\nby the window", face=[".....", "....#", "...#.", "#.#..", ".#..."])
    p.arrow(240, 160, 380, 160, BLUE, width=5)
    p.text(310, 140, "every 10 seconds", "sub", font_size="15px")
    rows = [("time (s)", "temperature", "light"), ("0", "21", "120"), ("10", "21", "118"), ("20", "22", "64"),
            ("30", "22", "61"), ("...", "...", "...")]
    for r, row in enumerate(rows):
        y = 90 + r * 36
        fill = "#e7f5ff" if r == 0 else ("#fff" if r % 2 else "#f8f9fa")
        p.add(f'<rect x="400" y="{y}" width="480" height="36" fill="{fill}" stroke="#adb5bd" stroke-width="1"/>')
        for c, cell in enumerate(row):
            p.text(480 + c * 160, y + 24, cell, "name" if r == 0 else "msg")
    p.text(640, 330, "MY_DATA, on the MICROBIT drive: one row per reading", "sub", font_size="15px")
    p.notes(395, ["Then plug it in: the table and a graph are waiting. Where was warmest? When did someone cover it?"])
    return p


def tune_as_text():
    p = Pic("A tune is text: each note says which note, and how long", 420)
    p.text(500, 130, '"C4:4"', "big", font_size="54px", font_family="Consolas, Menlo, monospace")
    for x, tx, label, sub, colour in ((432, 260, "C", "the note", RED), (480, 500, "4", "which C: the\nmiddle one", BLUE),
                                       (552, 740, ":4", "4 ticks long:\none beat", GREEN)):
        p.arrow(x, 150, tx, 225, colour, width=3)
        p.text(tx, 258, label, "name", fill=colour)
        for i, line in enumerate(sub.split("\n")):
            p.text(tx, 280 + i * 19, line)
    p.notes(360, ['"D4" after it has no length: it keeps the last one. A list of these in order is a whole tune.'])
    return p


def choose_story():
    # The talking adventure as Week 5's tutorial builds it (tutorials/w5_story.md): the places, and where A and B go.
    p = Pic("A talking adventure: A or B, at every turn", 520)
    def box(x, y, t, colour="#495057", fill="#f1f3f5"):
        w = len(t) * 9 + 34
        p.add(f'<rect x="{x - w / 2}" y="{y - 24}" width="{w}" height="40" rx="10" fill="{fill}" stroke="{colour}" stroke-width="2"/>')
        p.text(x, y + 2, t, "name", font_size="16px")
    def go(x1, y1, x2, y2, key, label, lx, ly):
        colour = BLUE if key == "A" else ORANGE
        p.arrow(x1, y1, x2, y2, colour)
        p.text(lx, ly, label, "name", fill=colour, font_size="15px")
    box(500, 100, "A dark cave")
    box(230, 250, "A forest")
    box(770, 250, "A tunnel: gold!", "#e67700", "#fff9db")
    box(230, 400, "Home: you win!", "#2f9e44", "#ebfbee")
    box(770, 400, "A dragon!", "#c92a2a", "#fff5f5")
    go(440, 124, 260, 222, "A", "A: walk outside", 290, 160)
    go(560, 124, 740, 222, "B", "B: light a torch", 715, 160)
    go(230, 274, 230, 372, "A", "A: climb a tree", 310, 330)
    go(770, 274, 770, 372, "A", "A: go deeper", 845, 330)
    go(715, 392, 290, 268, "B", "B: give it your gold", 500, 300)
    p.notes(470, ["The micro:bit says each place out loud, then waits for A or B. Every other choice goes back to the cave.",
                  "How much gold will you get home with?"])
    return p


def story_bag():
    # Week 5's Challenge 6 (tutorials/w5_challenges.md): a list as a bag of things, checked at the dragon.
    p = Pic("A bag of things: a list remembers what you're carrying", 470)
    steps = [("The start", "items = []", [], "#495057", "#f1f3f5"),
             ("You find a torch", 'items.append("torch")', ["torch"], "#e67700", "#fff9db"),
             ("You find a sword", 'items.append("sword")', ["torch", "sword"], "#e67700", "#fff9db"),
             ("A dragon!", 'if "sword" in items:', ["torch", "sword"], "#c92a2a", "#fff5f5")]
    for i, (place, code, bag, colour, fill) in enumerate(steps):
        x = 130 + i * 247
        p.add(f'<rect x="{x - 105}" y="76" width="210" height="40" rx="10" fill="{fill}" stroke="{colour}" stroke-width="2"/>')
        p.text(x, 102, place, "name", font_size="16px")
        if i < len(steps) - 1:
            p.arrow(x + 109, 96, x + 138, 96, "#333", width=3)
        p.text(x, 156, code, "msg", font_size="14px", fill=BLUE)
        # The bag: a sack, tied at the top, with the list inside.
        p.add(f'<path d="M{x - 30},190 Q{x - 80},230 {x - 78},290 Q{x - 76},330 {x},330 Q{x + 76},330 {x + 78},290 '
              f'Q{x + 80},230 {x + 30},190 Z" fill="#e9d5b5" stroke="#8b5a2b" stroke-width="2"/>')
        p.add(f'<path d="M{x - 34},184 L{x + 34},184" stroke="#8b5a2b" stroke-width="5" stroke-linecap="round"/>')
        if bag:
            for j, thing in enumerate(bag):
                p.text(x, 262 + j * 24, f'"{thing}"', "msg", font_size="15px")
        else:
            p.text(x, 272, "empty", "sub", font_size="15px")
    p.bubble(871, 372, "fight it: you win!", GREEN)
    p.text(871, 400, "(no sword? run!)", "sub", font_size="14px")
    p.notes(440, ["The bag is a list: append puts a thing in, and in checks if it's there, however far back you found it."])
    return p


def sense_think_act():
    p = Pic("Every robot: sense, think, act, over and over", 440)
    steps = [("Sense", "what's around me?", "distance, lines, light", "a wall, 8 cm ahead", BLUE, "#e7f5ff", "#74c0fc"),
             ("Think", "what should I do?", "the code: if, modes", "closer than 10 cm?", PURPLE, "#f3f0ff", "#b197fc"),
             ("Act", "do it", "wheels, lights, sound", "back off", GREEN, "#ebfbee", "#8ce99a")]
    for i, (big, a, b, eg, colour, fill, edge) in enumerate(steps):
        x = 180 + i * 320
        p.add(f'<rect x="{x - 120}" y="80" width="240" height="150" rx="16" fill="{fill}" stroke="{edge}" stroke-width="2"/>')
        p.text(x, 122, big, "big", fill=colour)
        p.text(x, 156, a, "sub", font_size="16px")
        p.text(x, 182, b, "sub", font_size="16px")
        p.bubble(x, 270, eg, colour)
        if i < 2:
            p.arrow(x + 126, 155, x + 194, 155, "#333")
    # Back round from Act to Sense: the loop.
    p.add('<path d="M820,300 C820,350 820,350 760,350 L240,350 C180,350 180,350 180,300" fill="none" stroke="#333" '
          'stroke-width="4" stroke-dasharray="10 8"/>')
    p.add('<polygon points="180,288 170,306 190,306" fill="#333"/>')
    p.text(500, 340, "...then sense again, many times a second: that's your while True loop", "sub", font_size="16px")
    p.notes(400, ["A robot vacuum, a self-driving car and a Mars rover all do this. So does your robot pet."])
    return p


def tank_steer():
    p = Pic("Your robot steers like a tank: two wheels, two speeds", 520)
    cases = [(180, 0, 60, 60, "drive(60, 60)", "straight on"),
             (500, -20, 20, 70, "drive(20, 70)", "curves left"),
             (820, -45, -50, 50, "drive(-50, 50)", "spins left, on the spot")]
    for x, angle, l, r, code, says in cases:
        p.robot(x, 210, angle=angle, left=l, right=r)
        p.text(x, 350, code, "msg")
        p.text(x, 378, says, "name")
    p.notes(440, ["No steering wheel: the wheels' speeds do the steering. The faster wheel goes round the outside.",
                  "Each speed is -100 (full backwards) to 100 (full forwards): drive(left, right)."])
    return p


def line_follow():
    p = Pic("Following a line: two eyes underneath, and three ifs", 560)
    cases = [(180, 0, (True, True), 50, 50, "both see black", "straight on"),
             (500, -40, (True, False), -30, 50, "only the left one", "turn left"),
             (820, 40, (False, True), 50, -30, "only the right one", "turn right")]
    for x, shift, under, l, r, sees, does in cases:
        # The black tape road, passing under the robot's front (shifted to the side it's drifted to).
        p.add(f'<rect x="{x + shift * 0.5 - 14}" y="70" width="28" height="300" fill="#222"/>')
        p.robot(x + 0, 230, under=under, left=l, right=r)
        p.text(x, 400, sees, "name")
        p.text(x, 426, does, "sub", font_size="16px")
    p.notes(480, ["The yellow dots are the line sensors: each only knows \"black\" or \"not black\".",
                  "Check them many times a second, and the wobbles add up to following the road."])
    return p

# ---- Python Hackers: pictures for the tutorial pages ----

def screen(p, x, y, lines=(), w=320, h=170, title=None, sub=None, draw=None):
    """The kit's OLED screen, centred on x, its top at y: a blue board, a black screen, white text lines.
    draw(p, sx, sy, scale): extra drawing in screen dots (128 x 64), scaled to the picture."""
    p.add(f'<rect x="{x - w / 2 - 14}" y="{y - 14}" width="{w + 28}" height="{h + 28}" rx="8" fill="#1f4f9a"/>')
    p.add(f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="{h}" fill="#05070c"/>')
    for i, line in enumerate(lines):
        p.text(x - w / 2 + 14, y + 34 + i * 30, line, "msg", fill="#cfe8ff", text_anchor="start", font_size="19px")
    if draw:
        draw(p, x - w / 2, y, w / 128)
    p._names(x, y + h + 46, title, sub)


def screen_button():
    p = Pic("The remote controls your micro:bit", 400)
    p.remote(140, 110, "the light strip's remote", "you press ON")
    p.arrow(190, 160, 300, 160, RED, wave=True)
    screen(p, 500, 110, ["Button 192"], w=300, h=90)
    p.microbit(830, 105, "your micro:bit", "button 192: a happy face", face=[".....", ".#.#.", ".....", "#...#", ".###."])
    p.notes(370, ["Each button has its own number. Your code decides what each one does: nobody built the remote for this."])
    return p


def circuit_or_code():
    p = Pic("Circuit or code? Find out which, before you change anything", 470)
    boxes = [(250, "1. Is the code right?", "Make it print what it's doing.", "Does it say the pin's on?", BLUE, "#e7f5ff"),
             (750, "2. Is the circuit right?", "Send the blink program", "to that pin. Does it blink?", GREEN, "#ebfbee")]
    for x, big, a, b, colour, fill in boxes:
        p.add(f'<rect x="{x - 210}" y="80" width="420" height="140" rx="16" fill="{fill}" stroke="{colour}" stroke-width="2"/>')
        p.text(x, 122, big, "big", fill=colour)
        p.text(x, 158, a, "sub", font_size="16px")
        p.text(x, 182, b, "sub", font_size="16px")
    p.bubble(250, 280, "says it's on, but the LED isn't lit?", BLUE)
    p.text(250, 320, "the code's fine: check the circuit", "name")
    p.bubble(750, 280, "the blink works?", GREEN)
    p.text(750, 320, "the circuit's fine: check your code", "name")
    p.notes(400, ["Test one thing at a time, and you know where the bug is. Guess, and you might \"fix\" the bit that was right."])
    return p


def drivers():
    p = Pic("A driver talks to the part, so your program doesn't have to", 560)
    # Your program, then the driver, then the part.
    p.add('<rect x="40" y="80" width="260" height="120" rx="12" fill="#f8f9fa" stroke="#adb5bd" stroke-width="2"/>')
    p.text(170, 120, "import oled", "msg")
    p.text(170, 148, 'oled.text("Hi", 0, 0)', "msg")
    p.text(170, 176, "oled.show()", "msg")
    p._names(170, 228, "your program", "says what it wants")
    p.arrow(306, 140, 384, 140)
    p.add(f'<rect x="390" y="80" width="250" height="120" rx="12" fill="#f3f0ff" stroke="#b197fc" stroke-width="2"/>')
    p.text(515, 122, "oled.py", "big", fill=PURPLE)
    p.text(515, 154, "turns words into dots, and", "sub", font_size="15px")
    p.text(515, 176, "sends them the screen's way", "sub", font_size="15px")
    p._names(515, 228, "the driver", "knows how the part works")
    p.arrow(646, 140, 712, 140, PURPLE)
    def hi(p, sx, sy, k):
        for x, y in ((0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (2, 2), (3, 0), (3, 1), (3, 2), (3, 3), (3, 4),
                     (5, 0), (5, 2), (5, 3), (5, 4)):
            d = k * 7  # big dots: the real screen's are tiny
            p.add(f'<rect x="{sx + 50 + x * d}" y="{sy + 30 + y * d}" width="{d - 2}" height="{d - 2}" fill="#cfe8ff"/>')
    screen(p, 845, 90, w=200, h=100, title="the part", sub="the screen", draw=hi)
    p.add('<line x1="40" y1="300" x2="960" y2="300" stroke="#dee2e6" stroke-width="2"/>')
    p.text(500, 340, "Where drivers come from", "name", font_size="20px")
    ways = [(180, "Built into MicroPython", ["import neopixel (light strips),", "music, radio, speech"], BLUE, "#e7f5ff"),
            (500, "A MakeCode extension", ["you add it: the light strip", "in Blocks to Python, Week 2"], ORANGE, "#fff4e6"),
            (820, "A file in your project", ["oled, ir and robot (the starter),", "or one you write yourself"], GREEN, "#ebfbee")]
    for x, big, lines, colour, fill in ways:
        p.add(f'<rect x="{x - 150}" y="365" width="300" height="120" rx="14" fill="{fill}" stroke="{colour}" stroke-width="2"/>')
        p.text(x, 400, big, "name", fill=colour)
        for i, line in enumerate(lines):
            p.text(x, 432 + i * 22, line, "sub", font_size="15px")
    p.notes(530, ["However it arrives, your program only uses its blocks or functions: the driver does the hard part."])
    return p


def binary_count():
    p = Pic("Count in binary with three LEDs: 5 is 4 + 1", 400)
    for i, (colour, worth, on) in enumerate(((RED, 4, True), ("#f59f00", 2, False), (GREEN, 1, True))):
        x = 300 + i * 200
        fill = colour if on else "#dee2e6"
        p.add(f'<path d="M{x - 30},210 L{x - 30},150 A30,30 0 0 1 {x + 30},150 L{x + 30},210 Z" fill="{fill}" '
              f'stroke="#495057" stroke-width="2"/>')
        if on:
            p.add(f'<circle cx="{x}" cy="160" r="52" fill="{colour}" opacity="0.18"/>')
        p.text(x, 250, f"worth {worth}", "name")
        p.text(x, 276, "on: 1" if on else "off: 0", "sub", font_size="16px")
    p.text(500, 330, "1 0 1  =  4 + 0 + 1  =  5", "msg", font_size="22px")
    p.notes(380, ["Each LED is worth twice the one to its right. Add up the ones that are on: that's the number."])
    return p


def screen_dashboard():
    p = Pic("Words and numbers: a dashboard on your screen", 330)
    screen(p, 500, 80, ["Temp: 21 C", "Light: 120", "Tilt: -40"], h=130)
    p.height = 290
    p.notes(262, ["The micro:bit's own sensors, each with a label. Twice a second it clears the screen and writes them again."])
    return p


def screen_etch():
    p = Pic("An Etch-a-Sketch: the buttons move the pen, and it leaves a line", 340)
    def scribble(p, sx, sy, k):
        pts = [(20, 50), (20, 20), (60, 20), (60, 40), (90, 40), (90, 12), (110, 12)]
        d = "M" + " L".join(f"{sx + x * k:.0f},{sy + y * k:.0f}" for x, y in pts)
        p.add(f'<path d="{d}" fill="none" stroke="#cfe8ff" stroke-width="{k:.1f}"/>')
        p.add(f'<circle cx="{sx + 110 * k:.0f}" cy="{sy + 12 * k:.0f}" r="{1.6 * k:.1f}" fill="#ffd43b"/>')
    screen(p, 500, 80, (), h=160, draw=scribble)
    p.notes(320, ["x goes across, 0 to 127. y goes down, 0 at the top to 63 at the bottom."])
    return p


def screen_house():
    p = Pic("Draw a picture: rectangles, lines and circles on the screen", 340)
    def house(p, sx, sy, k):
        def r(x, y, w, h):
            p.add(f'<rect x="{sx + x * k:.0f}" y="{sy + y * k:.0f}" width="{w * k:.0f}" height="{h * k:.0f}" '
                  f'fill="none" stroke="#cfe8ff" stroke-width="{k:.1f}"/>')
        r(30, 30, 40, 30); r(45, 44, 10, 16); r(34, 36, 8, 8)
        p.add(f'<path d="M{sx + 26 * k:.0f},{sy + 30 * k:.0f} L{sx + 50 * k:.0f},{sy + 12 * k:.0f} '
              f'L{sx + 74 * k:.0f},{sy + 30 * k:.0f}" fill="none" stroke="#cfe8ff" stroke-width="{k:.1f}"/>')
        p.add(f'<circle cx="{sx + 105 * k:.0f}" cy="{sy + 16 * k:.0f}" r="{9 * k:.0f}" fill="none" stroke="#cfe8ff" stroke-width="{k:.1f}"/>')
    screen(p, 500, 80, (), h=160, draw=house)
    p.notes(320, ["Challenge 1: a house with oled.rect(), a roof with oled.line(), and a sun with oled.circle()."])
    return p


def game_of_life():
    p = Pic("The Game of Life: a glider crawls across the screen", 420)
    frames = [[(1, 0), (2, 1), (0, 2), (1, 2), (2, 2)], [(0, 1), (2, 1), (1, 2), (2, 2), (1, 3)],
              [(2, 1), (0, 2), (2, 2), (1, 3), (2, 3)], [(1, 1), (2, 2), (3, 2), (1, 3), (2, 3)],
              [(2, 1), (3, 2), (1, 3), (2, 3), (3, 3)]]  # the start, then 4 steps: the start, moved down and right
    c = 28
    for i, cells in enumerate(frames):
        x0, y0 = 50 + i * 190, 100
        for gx in range(5):
            for gy in range(5):
                alive = (gx, gy) in cells
                p.add(f'<rect x="{x0 + gx * c}" y="{y0 + gy * c}" width="{c - 3}" height="{c - 3}" rx="4" '
                      f'fill="{"#2f9e44" if alive else "#f1f3f5"}"/>')
        p.text(x0 + 2.5 * c, y0 + 5 * c + 30, "the start" if i == 0 else f"step {i}", "name")
        if i < len(frames) - 1:
            p.arrow(x0 + 5 * c + 6, y0 + 2.5 * c, x0 + 5 * c + 44, y0 + 2.5 * c, "#333", width=3)
    p.notes(350, ["Alive with 2 or 3 neighbours: stays alive. Empty with exactly 3: born. Anything else: empty.",
                  "After 4 steps, the same shape, one square down and to the right. And on, and on."])
    return p


def brute_force():
    p = Pic("Brute force: try every code, and one of them must be right", 470)
    codes = [a + b + c + d for a in "AB" for b in "AB" for c in "AB" for d in "AB"]
    for i, code in enumerate(codes):
        x, y = 125 + (i % 8) * 108, 110 + (i // 8) * 80
        right = code == "ABBA"
        p.add(f'<rect x="{x - 46}" y="{y - 26}" width="92" height="44" rx="8" fill="{"#ebfbee" if right else "#f8f9fa"}" '
              f'stroke="{"#2f9e44" if right else "#adb5bd"}" stroke-width="2"/>')
        p.text(x, y + 4, code, "msg", fill="#1a7f37" if right else "#333")
    p.text(500, 300, "4 presses, A or B each time: 2 × 2 × 2 × 2 = 16 codes", "name")
    p.text(500, 330, "so 16 tries is the most it can ever take", "sub", font_size="16px")
    p.notes(400, ["A computer can try billions of passwords a second. That's why long passwords, and lockouts, matter."])
    return p


def fool_sensors():
    p = Pic("Every sensor sees just one thing. Fool that, and it never knows", 470)
    cols = [("PIR", "sees warmth that moves", "move very slowly,\nor hide behind card"),
            ("Door sensor", "feels a magnet", "hold a second magnet\nagainst it"),
            ("Secret code", "knows the presses", "watch over a shoulder\nas someone types it")]
    for i, (name, sees, trick) in enumerate(cols):
        x = 180 + i * 320
        p.add(f'<rect x="{x - 140}" y="80" width="280" height="110" rx="16" fill="#e7f5ff" stroke="#74c0fc" stroke-width="2"/>')
        p.text(x, 122, name, "big")
        p.text(x, 156, "only " + sees, "sub", font_size="16px")
        p.arrow(x, 196, x, 246, PURPLE, width=3)
        p.add(f'<rect x="{x - 140}" y="252" width="280" height="90" rx="16" fill="#f3f0ff" stroke="#b197fc" stroke-width="2"/>')
        for j, line in enumerate(trick.split("\n")):
            p.text(x, 290 + j * 22, line, "sub", font_size="16px", fill=PURPLE)
    p.notes(400, ["The fix: two different senses watching the same thing. A trick that fools one rarely fools the other."])
    return p


def phishing():
    p = Pic("Spot the phish: the signs to look for", 520)
    p.add('<rect x="330" y="80" width="340" height="330" rx="28" fill="#222"/>')
    p.add('<rect x="345" y="110" width="310" height="270" rx="6" fill="#f1f3f5"/>')
    p.add('<rect x="360" y="130" width="280" height="200" rx="14" fill="#fff" stroke="#ced4da" stroke-width="1.5"/>')
    msg = ["CONGRATULATIONS! You've", "won 10,000 free gems!", "Log in in the next 10", "minutes to claim:", "b1ockworld-gems.com"]
    for i, line in enumerate(msg):
        p.text(375, 160 + i * 32, line, "sub", fill="#222", font_size="16px", text_anchor="start")
    # Each sign: its label, and an arrow to the line of the message it's about (line i is at y = 154 + 32 i).
    for side, line, t in (("left", 1, "too good to be true"), ("left", 3, "hurry!"),
                          ("right", 2, "asks you to log in"), ("right", 4, "b1ock: a 1, not an L")):
        y = 154 + line * 32
        if side == "left":
            p.text(300, y + 6, t, "name", fill=RED, text_anchor="end")
            p.arrow(306, y, 366, y, RED, width=3)
        else:
            p.text(700, y + 6, t, "name", fill=RED, text_anchor="start")
            p.arrow(694, y, 634, y, RED, width=3)
    p.notes(460, ["Don't click, and don't reply. Tell a grown-up. Check in the app itself, never from the link."])
    return p


PICTURES = {
    "radio_groups": (BLOCKS, radio_groups),
    "pressure_pad": (BLOCKS, pressure_pad),
    "door_alarm": (BLOCKS, door_alarm),
    "touch_sensor": (BLOCKS, touch_sensor),
    "foil_sensor": (BLOCKS, foil_sensor),
    "remote_alarm": (BLOCKS, remote_alarm),
    "caesar_shift": (BLOCKS, caesar_shift),
    "codebook": (BLOCKS, codebook_idea),
    "message_list": (BLOCKS, message_idea),
    "cipher_key": (BLOCKS, cipher_idea),
    "double_cipher": (BLOCKS, double_cipher),
    "what_conducts": (BLOCKS, what_conducts),
    "headphone_plug": (BLOCKS, headphone_plug),
    "blocks_to_python": (BLOCKS, blocks_to_python),
    "python_keys": (BLOCKS, python_keys),
    "read_the_code": (BLOCKS, read_the_code),
    "treasure_hunt": (BLOCKS, treasure_hunt),
    "rubber_duck": (BLOCKS, rubber_duck),
    "data_log": (BLOCKS, data_log),
    "tune_as_text": (BLOCKS, tune_as_text),
    "choose_story": (BLOCKS, choose_story),
    "story_bag": (BLOCKS, story_bag),
    "echo": (HACKERS, echo),
    "record_replay": (HACKERS, record_replay),
    "replay_attack": (HACKERS, replay_attack),
    "rolling_code": (HACKERS, rolling_code),
    "alice_bob_eve": (HACKERS, alice_bob_eve),
    "end_to_end": (HACKERS, end_to_end),
    "paint": (HACKERS, paint),
    "screen_button": (HACKERS, screen_button),
    "circuit_or_code": (HACKERS, circuit_or_code),
    "binary_count": (HACKERS, binary_count),
    "drivers": (HACKERS, drivers),
    "screen_dashboard": (HACKERS, screen_dashboard),
    "screen_etch": (HACKERS, screen_etch),
    "screen_house": (HACKERS, screen_house),
    "game_of_life": (HACKERS, game_of_life),
    "brute_force": (HACKERS, brute_force),
    "fool_sensors": (HACKERS, fool_sensors),
    "phishing": (HACKERS, phishing),
    "sense_think_act": (HACKERS, sense_think_act),
    "tank_steer": (HACKERS, tank_steer),
    "line_follow": (HACKERS, line_follow),
}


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


# Pictures that also get an animated GIF beside the PNG: each frame is (the draw function's frame, tenths of a second).
ANIMATED = {"radio_groups": [(0, 12), (1, 6)] + [(2 + i, 2) for i in range(RADIO_STEPS)],
            "codebook": [(0, 20), (1, 15), (2, 3), (3, 3), (4, 3), (5, 3), (6, 15), (7, 15), (8, 35)]}


def make_gif(draw, frames, gif_path):
    """Draw each frame, turn it into a PNG, and join them into a GIF that loops (needs ffmpeg)."""
    if not shutil.which("ffmpeg"):
        print("no ffmpeg found, so no GIF")
        return
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        tmp, n = Path(tmp), 0
        for frame, tenths in frames:
            pic = draw(frame)
            svg = tmp / f"frame_{frame}.svg"
            svg.write_text(pic.svg(), encoding="utf-8", newline="\n")
            make_png(svg, tmp / f"frame_{frame}.png", pic.height, pic.width)
            for _ in range(tenths):                      # ten pictures a second: repeat each for as long as it shows
                shutil.copyfile(tmp / f"frame_{frame}.png", tmp / f"f{n:04d}.png")
                n += 1
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "10", "-i", str(tmp / "f%04d.png"), "-vf",
                        f"scale={WIDTH}:-1:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse", str(gif_path)],
                       check=True)
    print(f"wrote {gif_path}")


def main():
    only = set(sys.argv[1:])
    for name, (course, draw) in PICTURES.items():
        if only and name not in only:
            continue
        out_dir = MICROBIT_DIR / course / "ideas"
        out_dir.mkdir(exist_ok=True)
        pic = draw()
        svg_path = out_dir / f"{name}.svg"
        svg_path.write_text(pic.svg(), encoding="utf-8", newline="\n")
        print(f"wrote {svg_path}")
        make_png(svg_path, out_dir / f"{name}.png", pic.height, pic.width)
        if name in ANIMATED:
            make_gif(draw, ANIMATED[name], out_dir / f"{name}.gif")


if __name__ == "__main__":
    main()
