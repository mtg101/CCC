# microbit-module: ir@1.1.0
# ir.py: infrared, for reading, copying and sending remote control codes.
# The receiver's OUT on pin 8, the infrared LED on pin 0. Another pin? Say so after importing:
#   ir.RECEIVER = pin16      # the Keyestudio robot's receiver
# A driver is code that knows how to talk to a part, so your program doesn't have to.
# You don't need to change anything here, but you're welcome to read it.
# From Catford Coding Club's micro:bit to Pico course. GPL-3.0-or-later.
#
#   import ir
#   code = ir.receive()        # a remote's code, like "0x00FF30CF", or None if nothing came
#   ir.button(code)            # the button's number, from inside the code
#   ir.send("0x00FF30CF")      # be the remote: send a code from the infrared LED
#   flashes = ir.record()      # any remote's flashes, as a list of times, or None
#   ir.replay(flashes)         # send those flashes again, exactly
#
# receive() and send() speak three remote "languages" (protocols):
#   NEC, the code most cheap remotes use (and LG's TVs): "0x00FF30CF"
#   Samsung's: "SAMSUNG 0xE0E0F00F"
#   Sony's: "SONY 0xA90"
# record() and replay() don't care what the code means: they copy any remote.
#
# How a remote talks: flashes of infrared, each one flickering 38,000 times a second.
# The receiver only hears that flicker, and turns it into on and off on pin 8.
# NEC starts with a 9 ms flash and a 4.5 ms gap, then 32 short flashes:
# a short gap after one means 0, a long gap means 1. Samsung's is the same, but starts with a
# 4.5 ms flash. Sony's starts with a 2.4 ms flash, then 12, 15 or 20 flashes with short gaps:
# a short flash means 0, a long flash means 1.

from microbit import pin0, pin8
from machine import time_pulse_us
import utime

RECEIVER = pin8
LED = pin0

_ready = None   # the pin last got ready to listen on
LED.write_analog(0)
LED.set_analog_period_microseconds(26)  # 26 microseconds: 38,000 flickers a second

_times = [0] * 200


def _listen():
    """Get the receiver's pin ready to listen, if it's new: a program can change RECEIVER (on the robot, pin16)."""
    global _ready
    if RECEIVER is not _ready:
        RECEIVER.read_digital()
        RECEIVER.set_pull(RECEIVER.PULL_UP)  # the receiver's OUT is high until it hears a flash
        _ready = RECEIVER


def receive(wait=100):
    """Wait up to `wait` milliseconds for a remote's code. Gives back the code as text: "0x00FF30CF" (NEC),
    "SAMSUNG 0xE0E0F00F" or "SONY 0xA90". None if no code came, or a remote that speaks something else."""
    _listen()
    start = time_pulse_us(RECEIVER, 0, wait * 1000)   # the start flash says which protocol it is
    if 8000 < start < 10000:
        code = _gaps()
        return None if code is None else "0x%08X" % code
    if 4000 < start < 5000:
        code = _gaps()
        return None if code is None else "SAMSUNG 0x%08X" % code
    if 2000 < start < 3000:
        return _sony()
    return None


def _gaps():
    """NEC and Samsung: after the start flash, a 4.5 ms gap, then 32 bits, each a short gap (0) or a long one (1)."""
    if time_pulse_us(RECEIVER, 1, 10000) < 3500:      # a shorter gap: a held button's repeat, not a code
        return None
    code = 0
    for i in range(32):
        gap = time_pulse_us(RECEIVER, 1, 5000)
        if gap < 0:
            return None
        code = code * 2 + (1 if gap > 1000 else 0)
    return code


def _sony():
    """Sony: after the start flash, 12, 15 or 20 bits, each a short flash (0) or a long one (1)."""
    code = 0
    bits = 0
    while bits < 20:
        flash = time_pulse_us(RECEIVER, 0, 2000)      # nothing for 2 ms: the code's finished
        if flash < 0:
            break
        code = code * 2 + (1 if flash > 900 else 0)
        bits += 1
    if bits not in (12, 15, 20):
        return None
    digits = "%X" % code
    while len(digits) < (bits + 3) // 4:              # 3, 4 or 5 digits, so send() knows how many bits
        digits = "0" + digits
    return "SONY 0x" + digits


def _number(code):
    """The number in a code, and its protocol: ("NEC", 0x00FF30CF)."""
    if code.startswith("SAMSUNG "):
        return "SAMSUNG", int(code[8:], 16)
    if code.startswith("SONY "):
        return "SONY", int(code[5:], 16)
    return "NEC", int(code, 16)


def _sony_bits(code):
    """How many bits a Sony code has, from how many hexadecimal digits it's written with: 3, 4 or 5."""
    return {3: 12, 4: 15, 5: 20}[len(code) - len("SONY 0x")]


def button(code):
    """The button's number. NEC and Samsung: the third of the code's four bytes (in "0x00FF30CF", 30 in
    hexadecimal, so 48). Sony: its first 7 bits, which it sends backwards (in "SONY 0xA90", 21: the power button)."""
    protocol, number = _number(code)
    if protocol == "SONY":
        first7 = number >> (_sony_bits(code) - 7)
        command = 0
        for i in range(7):
            command = command * 2 + ((first7 >> i) & 1)
        return command
    return (number >> 8) & 0xFF


def record(wait=100):
    """Wait up to `wait` milliseconds for any remote, and time every flash and gap, in microseconds.
    Gives back the list of times, or None if nothing came."""
    _listen()
    first = time_pulse_us(RECEIVER, 0, wait * 1000)   # the first flash
    if first < 0:
        return None
    # Then time each gap (1) and flash (0) until the remote stops.
    _times[0] = first
    n = 1
    level = 1
    while n < len(_times):
        t = time_pulse_us(RECEIVER, level, 15000)
        if t < 0:
            break
        _times[n] = t
        n += 1
        level = 1 - level
    if n < 4:
        return None
    return _times[:n]


def replay(times):
    """Send a list of flash and gap times: flash, gap, flash, gap..."""
    when = utime.ticks_us()
    on = True
    for t in times:
        LED.write_analog(511 if on else 0)
        when = utime.ticks_add(when, t)
        while utime.ticks_diff(when, utime.ticks_us()) > 0:
            pass
        on = not on
    LED.write_analog(0)


def send(code):
    """Be the remote: send a code, like "0x00FF30CF", "SAMSUNG 0xE0E0F00F" or "SONY 0xA90"."""
    protocol, number = _number(code)
    if protocol == "SONY":
        bits = _sony_bits(code)
        times = [2400]
        for i in range(bits - 1, -1, -1):
            times.append(600)
            times.append(1200 if (number >> i) & 1 else 600)
        for repeat in range(3):            # Sony TVs only listen to a code sent three times
            replay(times)
            utime.sleep_ms(45 - sum(times) // 1000)
        return
    times = [9000 if protocol == "NEC" else 4500, 4500]
    for i in range(31, -1, -1):
        times.append(560)
        times.append(1690 if (number >> i) & 1 else 560)
    times.append(560)
    replay(times)
