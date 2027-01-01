# micro:bits: Python Hackers
## Week 6: Alarms, Scams and Secret Codes
Week 6 of 6. The micro:bit Python editor (where we write the code): https://python.microbit.org/

> **Parked (1 January 2027):** this was Week 6 of Python Hackers, which became [micro:bit to Pico](../README.md) without it. Kept as it was, in no course now: see [what's parked](README.md).

How every class works, and Python and breadboard tips: [the course page](../README.md#for-students-how-weeks-1-and-2-work).

**Asking for help?** Say what you're trying to do and what happens instead, like "the code turns the alarm on, but taking the magnet away doesn't set it off", not just "it's broken".

Last week you hijacked a robot. Today you're **white-hat hackers** for real: the people who find out how alarms, passwords and messages get broken into, so they can be kept safe, and who try to break in themselves (with permission!) to find the holes first. Crack a safe, build a burglar alarm and fool it, send secret messages and crack them, then the most useful thing of all: how to spot a crook's message.

**The one rule of hacking:** only ever try to break into your own things, or ones you've been asked to test. Breaking into anyone else's (a lock, a computer, an account, a message) is a crime, even "just to see".

**Coming up:** this week's big project, a burglar alarm with a door sensor and a motion sensor, switched on and off by your safe's secret code. Then you try to fool it. First, the safe.

### Start here: a safe
![The safe in the simulator: A, B, B, A pressed, each letter shown in turn, then a tick: it's open.](../images/week_6/safe.gif)

No wiring: the micro:bit's own buttons are the keypad. Each of you makes one, on your pair's two micro:bits (the one in the breakout, and the spare). The secret code is four presses of **A** and **B**:

```python
from microbit import *
import music

secret = "ABBA"
typed = ""

def press(letter):
    global typed
    typed = typed + letter
    display.show(letter)
    sleep(300)
    display.clear()
    if len(typed) == len(secret):
        if typed == secret:
            display.show(Image.YES)
            music.pitch(1047, 500, pin=None)
        else:
            display.show(Image.NO)
            music.pitch(131, 500, pin=None)
        typed = ""
        sleep(1000)
        display.clear()

while True:
    if button_a.was_pressed():
        press("A")
    if button_b.was_pressed():
        press("B")
```

[Send it](#send-it-to-your-microbit), and type **A, B, B, A**: a tick! Type anything else: a cross.

- `typed` collects the presses. When it's as long as the secret, the safe checks it, then empties `typed` for the next try.
- `len()` is how long a string is: `len("ABBA")` is 4.
- `global typed` lets `press()` change the `typed` up at the top: without it, Python would make a new `typed` just inside the function, and forget it each time.
- `button_a.was_pressed()` is true once for each press, even if it happened while the micro:bit was busy showing a letter.

### Today
Each one opens in a new tab. Go in order: each one builds on the last.

**Warm up:**
1. **[Crack your partner's safe](tutorials/w6_crack_the_safe.md):** each of you makes a safe, then you swap, and count your tries. Brute force, and how long a password needs to be.
   - **Talk about:** your safe has 16 codes; a phone PIN has 10,000. Why does three random words beat `P4ssw0rd`?

**This week's big project: a burglar alarm**

A real burglar alarm's two sensors: the door sensor from Blocks to Python (a magnet on the door, a switch on the frame) and a motion sensor that sees warm bodies. Your safe's code turns it on as you leave, and off when you come back. Then try to fool it.

![Wiring diagram of the burglar alarm, the big project's whole circuit: the PIR standing in f3 to f5 on pin 8, the door sensor on pin 12 (its leads on crocodile clips, onto jumper wires in f9 and f13), and the screen on pins 19 and 20, all powered from the top plus and minus lines.](../diagrams/alarm_oled.png)

2. **[A burglar alarm](tutorials/w6_burglar_alarm.md):** build it in two steps, then arm it with your code, and test it like a white-hat hacker.
3. **[Fool the sensors](tutorials/w6_fool_the_sensors.md):** every sensor sees just one thing. Fool it, and the alarm never knows. And the easiest way in of all: just ask.
   - **Talk about:** why do real alarms have more than one kind of sensor? And why do crooks so often just ask?

**Secret codes, with the pair next to you**

4. **[Secret messages, and crack them](tutorials/w6_secret_messages.md):** two pairs together, with a radio group from an assistant: one of you is Alice, one Bob, and two are Eve, the spy. Swap, so everyone's Eve once.
   - **Talk about:** Eve tried all 25 keys in a second. Why do real keys need to be enormous?

![Alice and Bob both know the key, shift 3. Alice's MEET AT THE DOOR goes over the radio as PHHW DW WKH GRRU, and Bob turns it back. Eve hears only PHHW DW WKH GRRU.](../ideas/alice_bob_eve.png)

### Last 10 minutes: spot the phish
5. **[Spot the phish, and a family password](tutorials/w6_phishing.md):** six messages: which are crooks?
   - **Talk about:** the best code in the world can't help if a crook tricks you into handing over the key. Set up a family password at home, and never tell anyone what it is.

### More
- **[End-to-end encryption, and the paint trick](tutorials/w6_key_exchange.md):** agree a secret key while Eve listens, the way your phone does.
- **[Change it, and challenges: better locks, better alarms, better codes](tutorials/w6_challenges.md):** lock them out, a leaky safe, time to leave, a log, a robot burglar, crack it by counting, a one-time pad, flashing lights by radio (a light strip), and more.

### Send it to your micro:bit
Try your code in the simulator first (on the right of the editor): it runs your program, and anything it `print`s shows under it (click **Show serial**). It can't light your LEDs or read your parts: it prints what would be on the screen instead. Then plug the USB cable into the micro:bit, in its slot on the breakout, and click **Send to micro:bit**.
- **The first time** (and whenever you swap laptop or micro:bit), follow the steps and pick your micro:bit from the list (like [connecting in MakeCode](../../connecting.md)). It's slow the first time, because it puts MicroPython onto your micro:bit.
- **After that,** it goes straight on, and your circuit comes to life. Changed your code? Send it again.
- **Send to micro:bit doesn't work?** Click **Save** instead, and drag the file it downloads onto the **MICROBIT** drive.

### Before you go
- Unplug the USB cables, then put every part back in the kit box (the door sensor, its magnet and its 2 crocodile leads too), and every micro:bit back where an assistant says.
- **Show your family** at pickup: let them try to crack your safe, try the spot-the-phish messages on them, and **choose a family password** together. Read [Staying safe](staying_safe.md) with them: more scams to watch for, and where to get help.
- **Carry on at home: take your code home as a QR code.** In the editor, click in your code and press **Ctrl+A**, then **Ctrl+C**. Open **[mtg101.github.io/CCC/code](https://mtg101.github.io/CCC/code)**, paste it in (**Ctrl+V**), click **Make the QR code**, and scan it with a phone (your family's, at pickup). Your code is inside the link: nothing is uploaded. At home, the page tells you to start from [the starter](../drivers/hackers.hex), for the drivers. [Step by step](../../saving.md#the-microbit-python-editor-pythonmicrobitorg-take-your-code-home).

### For families
- **What we did:** Your child built a safe and a burglar alarm, fooled its sensors, sent secret codes, and learned to spot a phishing message. Please choose a **family password** together, and read [Staying safe](staying_safe.md): more scams to watch for, and where to get help.
- **At home:** Open the link from the QR code your child made at pickup (send it from the phone to a computer): it shows the program, and how to put it into [python.microbit.org](https://python.microbit.org/), where it runs in the simulator, no micro:bit needed.
- **Want to buy the kit to try at home?**
  - **A micro:bit:** the **micro:bit V2 Go** kit (the micro:bit, a USB cable and a battery pack), about £18 plus postage, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack).
  - **The alarm's sensors:** [section 5](BOM.md#5-sensors) of our shopping list.

---

[← Week 5](week_5.md) · [All the parked weeks](README.md)
