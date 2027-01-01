# microbit-module: oled@1.0.0
# oled.py: a driver for the 128 x 64 OLED screen (SSD1306, I2C), on pins 19 and 20.
# A driver is code that knows how to talk to a part, so your program doesn't have to.
# You don't need to change anything here, but you're welcome to read it.
# From Catford Coding Club's micro:bit to Pico course. GPL-3.0-or-later.
#
#   import oled
#   oled.text("Hello!", 0, 0)   # words, across (0 to 127), down (0 to 63)
#   oled.show()                 # nothing appears until you show it
#
# Also: oled.clear(), oled.pixel(x, y), oled.line(x1, y1, x2, y2),
# oled.rect(x, y, width, height), oled.rect(..., fill=True), oled.circle(x, y, r),
# and oled.text(words, x, y, size=2) for big letters. Every one takes on=0 to rub out.
# In the simulator, or on a micro:bit with no screen, show() prints the screen's words instead (Show serial).
#
# How it talks to the screen (the same way as the club's first breadboard screen demo, which ran on a real
# screen in December 2026): the screen's dots come in 8 PAGES, each 8 rows tall and 128 columns wide, and one
# byte is one column of 8 dots in a page, the top dot in its lowest bit. show() sends the 8 pages, each with
# a 0x40 in front ("dots follow"). Commands go one at a time, with a 0x00 in front ("a command follows").

from microbit import i2c, Image, sleep

WIDTH = 128
HEIGHT = 64

_pages = [bytearray(WIDTH + 1) for _ in range(HEIGHT // 8)]
for _page in _pages:
    _page[0] = 0x40
_words = []        # what's been written, for the simulator
_set_up = False    # show() sets the screen up first
_found = True

i2c.init(freq=400000)   # fast: a whole screen takes about 25 ms
_answered = i2c.scan()
_simulator = len(_answered) > 100  # the simulator answers on every address
ADDRESS = 0x3D if 0x3D in _answered and 0x3C not in _answered else 0x3C  # most screens are 0x3C, a few 0x3D


def _command(*codes):
    for c in codes:
        i2c.write(ADDRESS, bytes([0x00, c]))


def clear():
    """Rub everything out (show() to see it)."""
    global _words
    for page in _pages:
        for i in range(1, WIDTH + 1):
            page[i] = 0
    _words = []


def pixel(x, y, on=1):
    """Light one dot: x across (0 to 127), y down (0 to 63)."""
    if 0 <= x < WIDTH and 0 <= y < HEIGHT:
        page = _pages[y // 8]
        if on:
            page[x + 1] |= 1 << (y % 8)
        else:
            page[x + 1] &= ~(1 << (y % 8))


def line(x1, y1, x2, y2, on=1):
    """A straight line from (x1, y1) to (x2, y2)."""
    dx = abs(x2 - x1)
    dy = -abs(y2 - y1)
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    err = dx + dy
    while True:
        pixel(x1, y1, on)
        if x1 == x2 and y1 == y2:
            return
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x1 += sx
        if e2 <= dx:
            err += dx
            y1 += sy


def rect(x, y, width, height, on=1, fill=False):
    """A rectangle, with its top left corner at (x, y)."""
    if fill:
        for row in range(y, y + height):
            line(x, row, x + width - 1, row, on)
    else:
        line(x, y, x + width - 1, y, on)
        line(x, y + height - 1, x + width - 1, y + height - 1, on)
        line(x, y, x, y + height - 1, on)
        line(x + width - 1, y, x + width - 1, y + height - 1, on)


def circle(x, y, r, on=1, fill=False):
    """A circle, centred on (x, y), r dots from the middle to the edge."""
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            d = dx * dx + dy * dy
            if d <= r * r + r and (fill or d >= r * r - r):
                pixel(x + dx, y + dy, on)


def text(words, x=0, y=0, size=1, on=1):
    """Words in the micro:bit's own letters, 6 dots across each (size 2: twice as big).
    Too long for the line? It carries on underneath."""
    words = str(words)
    _words.append(words)
    if len(_words) > 8:
        _words.pop(0)
    start = x
    for letter in words:
        if x + 5 * size > WIDTH:
            x = start
            y += 8 * size
        shape = Image(letter)
        for row in range(5):
            for col in range(5):
                if shape.get_pixel(col, row):
                    for a in range(size):
                        for b in range(size):
                            pixel(x + col * size + a, y + 1 + row * size + b, on)
        x += 6 * size


def _setup():
    _command(0xAE,              # screen off while setting up
             0xD5, 0x80,        # clock
             0xA8, 0x3F,        # 64 rows
             0xD3, 0x00,        # no offset
             0x40,              # start at row 0
             0x8D, 0x14,        # turn on the screen's own voltage booster
             0x20, 0x00,        # fill left to right, then page by page
             0xA1, 0xC8,        # the right way up
             0xDA, 0x12,        # how the rows are wired
             0x81, 0xCF,        # brightness
             0xD9, 0xF1,
             0xDB, 0x40,
             0xA4,              # show what's in memory
             0xA6,              # white on black
             0xAF)              # screen on


def show():
    """Send the picture to the screen. A wobbly wire can make the screen miss it: then it sets the screen
    up again and tries again, up to 3 times, before giving up on this picture (rather than stopping).
    No screen at all? It prints the screen's words instead, like the simulator: see them under Show serial."""
    global _set_up, _found
    if _simulator:
        print("Screen: " + " | ".join(_words))
        return
    for attempt in range(3 if _found else 1):    # no screen last time: just one quick try
        try:
            if not _set_up:
                _setup()
                _set_up = True
            _command(0x21, 0, WIDTH - 1,          # columns 0 to 127
                     0x22, 0, HEIGHT // 8 - 1)    # pages 0 to 7
            for page in _pages:
                i2c.write(ADDRESS, page)
            _found = True
            return
        except OSError:
            _set_up = False
            if _found:
                sleep(10)
    if _found:
        print("No screen found: check its 4 wires. Until then, what it would show comes here:")
    _found = False
    print("Screen: " + " | ".join(_words))


clear()
