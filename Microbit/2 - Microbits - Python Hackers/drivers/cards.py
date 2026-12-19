# microbit-module: cards@1.0.0
# cards.py: a driver for the card reader (RC522 / MFRC522), on pins 13 to 16.
# A driver is code that knows how to talk to a part, so your program doesn't have to.
# You don't need to change anything here, but you're welcome to read it.
# From Catford Coding Club's Python Hackers course. GPL-3.0-or-later.
# It follows the steps in NXP's MFRC522 data sheet, the same ones every RC522 library uses.
#
#   import cards
#   card = cards.read()   # the number of the card held to the reader, or None if there isn't one
#
# Wiring: SCK pin 13, MISO pin 14, MOSI pin 15, SDA (chip select) pin 16, 3.3V and GND.
# In the simulator there's no reader: read() gives back None, and it says so.

from microbit import spi, pin13, pin14, pin15, pin16, sleep

SELECT = pin16

_COMMAND = 0x01
_IRQ_ON = 0x02
_IRQ = 0x04
_ERROR = 0x06
_FIFO = 0x09
_FIFO_LEVEL = 0x0A
_CONTROL = 0x0C
_BIT_FRAMING = 0x0D
_MODE = 0x11
_TX_CONTROL = 0x14
_TX_ASK = 0x15
_T_MODE = 0x2A
_T_PRESCALER = 0x2B
_T_RELOAD_HIGH = 0x2C
_T_RELOAD_LOW = 0x2D

_IDLE = 0x00
_TRANSCEIVE = 0x0C
_RESET = 0x0F

_two = bytearray(2)


def _write(register, value):
    SELECT.write_digital(0)
    _two[0] = (register << 1) & 0x7E
    _two[1] = value
    spi.write(_two)
    SELECT.write_digital(1)


def _read(register):
    SELECT.write_digital(0)
    _two[0] = ((register << 1) & 0x7E) | 0x80
    _two[1] = 0
    spi.write_readinto(_two, _two)
    SELECT.write_digital(1)
    return _two[1]


def _set_bits(register, bits):
    _write(register, _read(register) | bits)


def _clear_bits(register, bits):
    _write(register, _read(register) & ~bits)


def _talk(data):
    """Send bytes to a card, and give back what it answers (and how many bits), or None."""
    _write(_IRQ_ON, 0xF7)
    _clear_bits(_IRQ, 0x80)
    _set_bits(_FIFO_LEVEL, 0x80)   # empty the queue
    _write(_COMMAND, _IDLE)
    for byte in data:
        _write(_FIFO, byte)
    _write(_COMMAND, _TRANSCEIVE)
    _set_bits(_BIT_FRAMING, 0x80)  # start sending
    for i in range(2000):
        irq = _read(_IRQ)
        if irq & 0x31:             # an answer, finished, or the timer ran out
            break
    _clear_bits(_BIT_FRAMING, 0x80)
    if not irq & 0x30 or irq & 0x01 or _read(_ERROR) & 0x1B:
        return None, 0
    count = _read(_FIFO_LEVEL)
    last_bits = _read(_CONTROL) & 0x07
    bits = (count - 1) * 8 + last_bits if last_bits else count * 8
    answer = [_read(_FIFO) for i in range(min(count, 16))]
    return answer, bits


def read():
    """The number of the card on the reader, or None if there isn't one."""
    if not _found:
        return None
    _write(_BIT_FRAMING, 0x07)          # "is anyone there?" is only 7 bits long
    answer, bits = _talk([0x26])
    if answer is None or bits != 0x10:
        return None
    _write(_BIT_FRAMING, 0x00)
    answer, bits = _talk([0x93, 0x20])  # "tell me your number"
    if answer is None or len(answer) != 5:
        return None
    if answer[0] ^ answer[1] ^ answer[2] ^ answer[3] != answer[4]:
        return None                     # the check byte doesn't match: a bad read
    number = 0
    for byte in answer[:4]:
        number = number * 256 + byte
    return number


def _start():
    spi.init(baudrate=1000000, sclk=pin13, miso=pin14, mosi=pin15)
    SELECT.write_digital(1)
    _write(_COMMAND, _RESET)
    sleep(50)                           # it restarts
    _write(_T_MODE, 0x8D)
    _write(_T_PRESCALER, 0x3E)
    _write(_T_RELOAD_LOW, 30)
    _write(_T_RELOAD_HIGH, 0)
    _write(_TX_ASK, 0x40)
    _write(_MODE, 0x3D)
    _set_bits(_TX_CONTROL, 0x03)        # the aerial on


_start()
_found = _read(0x37) not in (0x00, 0xFF)  # its version number: 0 or 255 means nobody answered
if not _found:
    print("No card reader found: check its wires")
