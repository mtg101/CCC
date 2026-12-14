"""Draw the idea pictures for the micro:bit handouts: how an idea works, rather than how to wire it (an echo, a
replay attack, Alice, Bob and Eve, the paint trick...). An SVG, plus a PNG made from it, for each one.

Run from the top folder:   python Microbit/tools/draw_ideas.py              (all of them)
                           python Microbit/tools/draw_ideas.py paint echo   (just these)

Each picture goes in its course's ideas/ folder. Change a picture here and rerun: never edit the SVG or PNG by hand.
The wiring diagrams are drawn by draw_wiring.py, in the same style.

    micro:bits: Blocks to Python, ideas/:
        radio_groups     Week 2: micro:bits only hear their own radio group
        what_conducts    Week 2: testing what conducts with two crocodile clips
        read_the_code    Week 4: read it, guess, run it, check
        treasure_hunt    Week 6: the detector's number goes up as you get closer to the beacon
        rubber_duck      Week 6: explain your code out loud, and spot the bug
    micro:bits: Python Hackers, ideas/:
        echo             Week 2: how the distance sensor measures, with an echo
        record_replay    Week 3: record a remote's code, then play it back
        replay_attack    Week 5: the spy copies the key fob's message, and the door opens
        rolling_code     Week 5: a new message every press, so a copy is no use
        alice_bob_eve    Week 5: a Caesar-scrambled message: Bob can read it, Eve can't
        end_to_end       Week 5: what the servers in the middle can see, with and without end-to-end encryption
        paint            Week 5: the paint trick: agree a secret colour while Eve watches
    micro:bits: Python Robotics, ideas/:
        sense_think_act  the course sketch's big idea: every robot senses, thinks and acts, over and over
"""
import shutil
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

MICROBIT_DIR = Path(__file__).resolve().parent.parent
BLOCKS = "1 - Microbits - Blocks to Python"
HACKERS = "2 - Microbits - Python Hackers"
ROBOTICS = "3 - Microbits - Python Robotics"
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
    def __init__(self, title, height):
        self.height = height
        self.out = [f'<text x="{WIDTH / 2}" y="44" class="title">{escape(title)}</text>']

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
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{self.height}" '
                f'viewBox="0 0 {WIDTH} {self.height}"><style>{STYLE}</style>'
                f'<rect width="{WIDTH}" height="{self.height}" fill="#fff"/>' + "\n".join(self.out) + "</svg>")


HEART = [".#.#.", "#####", "#####", ".###.", "..#.."]
OPEN_FACE = ["....#", "...#.", "#.#..", ".#...", "....."]


def radio_groups():
    p = Pic("Radio groups: you only hear your own group", 470)
    p.add('<rect x="40" y="80" width="440" height="270" rx="16" fill="#e7f5ff" stroke="#74c0fc" stroke-width="2"/>')
    p.add('<rect x="520" y="80" width="440" height="270" rx="16" fill="#fff4e6" stroke="#ffa94d" stroke-width="2"/>')
    p.text(260, 112, "Group 1", "big")
    p.text(740, 112, "Group 2", "big")
    p.microbit(150, 150, "you", face=HEART)
    p.microbit(370, 150, "your partner", face=HEART)
    p.microbit(630, 150, "another pair")
    p.microbit(850, 150, "another pair")
    p.arrow(215, 190, 305, 190, BLUE, wave=True)
    p.arrow(695, 190, 785, 190, ORANGE, wave=True)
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
    p.remote(160, 130, "the remote", "you press a button")
    p.arrow(200, 170, 450, 170, RED, wave=True)
    p.bubble(325, 145, "0x00FF30CF", RED)
    p.microbit(520, 130, "your micro:bit", "the receiver hears it,\nand remembers it")
    p.text(80, 330, "2. Replay", "big", text_anchor="start")
    p.microbit(300, 360, "your micro:bit", "its infrared LED\nplays it back")
    p.arrow(365, 400, 650, 400, RED, wave=True)
    p.bubble(507, 375, "0x00FF30CF", RED)
    p.microbit(720, 360, "your partner's micro:bit", "it can't tell the copy\nfrom the real remote")
    return p


def replay_attack():
    p = Pic("A replay attack: Eve copies the key fob", 560)
    p.microbit(150, 110, "key fob", "presses A")
    p.door(820, 100, "the door", "opens for 3 seconds")
    p.arrow(215, 150, 770, 150, BLUE, wave=True)
    p.bubble(495, 125, "open swordfish", BLUE)
    p.person(495, 200, "Eve, the spy", PURPLE, "hears it, and copies it")
    p.arrow(495, 160, 495, 195, PURPLE, dash="4 6", width=3)
    p.arrow(550, 270, 772, 205, PURPLE, wave=True)
    p.bubble(640, 300, "open swordfish", PURPLE)
    p.text(820, 300, "OPEN!", "big no")
    p.notes(440, ["The secret word doesn't help: Eve doesn't need to understand the message, only copy it.",
                  "Real car keys and garage doors had exactly this problem."])
    return p


def rolling_code():
    p = Pic("A rolling code: every press sends a new message", 520)
    p.microbit(130, 110, "key fob", "counts its presses")
    p.door(840, 100, "the door", "remembers the last one")
    for i, (t, y) in enumerate((("open1", 120), ("open2", 160), ("open3", 200))):
        p.arrow(195, y, 790, y, BLUE, width=3)
        p.bubble(330 + i * 140, y - 6, t, BLUE)
    p.person(480, 270, "Eve", PURPLE, "replays open2")
    p.arrow(530, 330, 790, 330, PURPLE, wave=True)
    p.bubble(660, 305, "open2", PURPLE)
    p.text(840, 325, "Used already:", "sub")
    p.text(840, 350, "Stays shut!", "big ok")
    p.notes(450, ["The door only opens for a number bigger than the last one it saw, so a copy is no use."])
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


def treasure_hunt():
    p = Pic("The treasure hunt: the closer you get, the stronger the signal", 430)
    p.add('<rect x="770" y="80" width="190" height="230" rx="16" fill="#fff4e6" stroke="#ffa94d" stroke-width="2"/>')
    p.microbit(865, 130, "the beacon", "hidden, beeping\nby radio", face=HEART)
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


def sense_think_act():
    p = Pic("Every robot: sense, think, act, over and over", 440)
    steps = [("Sense", "what's around me?", "sonar, lines, camera", "a wall, 8 cm ahead", BLUE, "#e7f5ff", "#74c0fc"),
             ("Think", "what should I do?", "the code: if, modes", "closer than 10 cm?", PURPLE, "#f3f0ff", "#b197fc"),
             ("Act", "do it", "wheels, gripper, lights", "turn left", GREEN, "#ebfbee", "#8ce99a")]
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
    p.text(500, 340, "...then sense again, many times a second", "sub", font_size="16px")
    p.notes(400, ["A robot vacuum, a self-driving car and a Mars rover all do this. Each week adds a new way to sense or act."])
    return p


PICTURES = {
    "radio_groups": (BLOCKS, radio_groups),
    "what_conducts": (BLOCKS, what_conducts),
    "read_the_code": (BLOCKS, read_the_code),
    "treasure_hunt": (BLOCKS, treasure_hunt),
    "rubber_duck": (BLOCKS, rubber_duck),
    "echo": (HACKERS, echo),
    "record_replay": (HACKERS, record_replay),
    "replay_attack": (HACKERS, replay_attack),
    "rolling_code": (HACKERS, rolling_code),
    "alice_bob_eve": (HACKERS, alice_bob_eve),
    "end_to_end": (HACKERS, end_to_end),
    "paint": (HACKERS, paint),
    "sense_think_act": (ROBOTICS, sense_think_act),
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


def make_png(svg_path, png_path, height):
    browser = find_browser()
    if not browser:
        print("no Edge or Chrome found, so no PNG (the SVG is fine on its own)")
        return
    subprocess.run([browser, "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                    f"--window-size={WIDTH},{height}", f"--screenshot={png_path}", svg_path.as_uri()],
                   check=True, capture_output=True)
    print(f"wrote {png_path}")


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
        make_png(svg_path, out_dir / f"{name}.png", pic.height)


if __name__ == "__main__":
    main()
