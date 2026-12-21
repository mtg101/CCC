# micro:bits: Python Hackers
## Week 4: Alarms, Locks and Safes
Week 4 of 6. The micro:bit Python editor (where we write the code): https://python.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-hack-4](https://mtg101.github.io/CCC/mb-hack-4)** ([TV version](https://mtg101.github.io/CCC/mb-hack-4/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

**Asking for help?** Say what you're trying to do and what happens instead, like "my card turns the alarm on, but taking the magnet away doesn't set it off", not just "it's broken".

Last week you hacked remote controls. Now you're **white-hat hackers** for real: the people who find out how buildings, money and computers get broken into, so they can be kept safe, and who try to break in themselves (with permission!) to find the holes first. Today: crack a safe, see how a real lock is picked, then build a door with a card reader and a burglar alarm that logs everything, and find out how to fool it.

**The one rule of lock picking, and of hacking:** only ever pick a lock you own, or one the owner has said you can. Computers are the same: only ever try to break into your own, or one you've been asked to test. Breaking into anyone else's is a crime, even "just to see".

**Coming up, at the end:** this week's big project, a door that only opens for the right card, keeps a log of everyone who swipes, and has a burglar alarm. Then you try to fool it. First, a warm up, to get you there, and a real lock picked on the big TV.

### Start here: a safe
![The safe in the simulator: A, B, B, A pressed, each letter shown in turn, then a tick: it's open.](images/week_4/safe.gif)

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
1. **[Crack your partner's safe](tutorials/w4_crack_the_safe.md):** your pair has two micro:bits, so each of you makes a safe, then you swap, and count your tries. Brute force, and how long a password needs to be.
   - **Talk about:** your safe has 16 codes; a phone PIN has 10,000. Why does three random words beat `P4ssw0rd`?
2. **[What's my card's number?](tutorials/w4_card_number.md)** Wire up a card reader, and read your card and key fob.
   - **Talk about:** a card only says its number, the same every time. Where else do you tap a card? What would a crook need to copy one?

**Watch, all together: a real lock picked**

3. **[How a real lock is picked](tutorials/w4_lock_picking.md):** when the teacher calls everyone, stop where you are (hands off the breadboard) and watch the big TV: a camera shows a see-through lock, close up, while your teacher picks it. Read along on the page.
   - **Talk about:** the lock gives its secret away one pin at a time. Why is that much easier to crack than guessing the whole key? And which of your safes did the same?

**This week's big project: a door with an alarm**

A door that only opens for the cards on its list, and keeps a log of every swipe, allowed or not. Then add a burglar alarm with two sensors, test it, and try to fool it.

![Wiring diagram of the alarmed door, the big project's whole circuit: the card reader standing up in f3 to f10, the PIR in f16 to f18 on pin 8, the door sensor on pin 12 (its leads on crocodile clips, onto jumper wires in row i), and the screen on pins 19 and 20, all powered from the top plus and minus lines.](diagrams/door_alarm.png)

4. **[A door with an audit trail](tutorials/w4_audit_trail.md):** only the cards on the list get in, and a log of every swipe.
   - **Talk about:** your log keeps the cards that **didn't** get in, too. Why?
5. **[Add a burglar alarm, and test it](tutorials/w4_burglar_alarm.md):** a motion sensor and a door sensor, step by step, then a test table, then one of you is the burglar.
   - **Talk about: [why keep a log?](tutorials/w4_why_keep_a_log.md)** A burglar or the cat, a fire register, a lost card, wiping the evidence, and who should be allowed to read it.
6. **[Fool the sensors](tutorials/w4_fool_the_sensors.md):** try the tricks on your own alarm. Then how real doors get opened from the outside: a badly placed **REX** sensor (**R**equest to **EX**it: a motion sensor like your PIR, above the inside of a door, that unlocks it when someone walks up to leave), or just asking.
   - **Talk about:** every sensor sees just one thing. Why do real alarms use two different ones? [Where should a REX sensor go](tutorials/w4_fool_the_sensors.md#the-door-that-opens-itself-a-rex-sensor), so a balloon through the gap can't open the door?
   - **Talk about:** [why fool a sensor at all, when you can ask](tutorials/w4_fool_the_sensors.md#or-just-ask-social-engineering)? Someone at the door says they've forgotten their card: what do you do? And a stranger at the school gate who says "your mum sent me"?

### More
- **[Change it, and challenges: better locks, better alarms](tutorials/w4_challenges.md):** lock them out, a leaky safe, time to leave, two-factor, a tripwire, a robot burglar, and more.

### Send it to your micro:bit
Try your code in the simulator first (on the right of the editor): it runs your program, and anything it `print`s shows under it (click **Show serial**). It can't light your LEDs or read your parts: it prints what would be on the screen instead. Then plug the USB cable into the micro:bit, in its slot on the breakout, and click **Send to micro:bit**.
- **The first time** (and whenever you swap laptop or micro:bit), follow the steps and pick your micro:bit from the list (like [connecting in MakeCode](../connecting.md)). It's slow the first time, because it puts MicroPython onto your micro:bit.
- **After that,** it goes straight on, and your circuit comes to life. Changed your code? Send it again.
- **Send to micro:bit doesn't work?** Click **Save** instead, and drag the file it downloads onto the **MICROBIT** drive.
### Before you go
- Unplug the USB cable, then put every part back in the kit box (count the cards and fobs, the door sensor's magnet and its 2 crocodile leads!), so it's all there next week. Keep your paper with the card numbers in the box too.
- **Show your family** at pickup: let them try to crack your safe, and tell them what a log is for.
- **Carry on at home:** python.microbit.org has no share links. Everything on this week's pages is there to type in again at home (start from [the starter](drivers/hackers.hex)), so copy **your own changes** onto paper before you go. More: [Keeping your projects](../saving.md).

---

[← Week 3](week_3.md) · [All weeks](students.md) · [Week 5 →](week_5.md)
