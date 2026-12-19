# micro:bits: Python Hackers
## Week 5: Radio Spies and Secret Codes
Week 5 of 6. The micro:bit Python editor (where we write the code): https://python.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-hack-5](https://mtg101.github.io/CCC/mb-hack-5)** ([TV version](https://mtg101.github.io/CCC/mb-hack-5/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

**Asking for help?** Say what you're trying to do and what happens instead, like "our key fob opens the door, but when the spy replays it nothing happens", not just "it's broken".

Car key fobs, garage doors, wireless doorbells and contactless cards all send radio messages. But radio is like shouting across a room: **anyone** nearby can hear. In Week 3 you recorded a remote control's code and played it back. Radio's the same, but it goes through walls. Today your team builds a radio door, spies on it, breaks in, and makes it harder to break. Then: how to send messages the spy can hear, but can't read.

![A replay attack: the key fob sends open swordfish to the door. Eve, the spy, hears it and copies it, then sends the same message herself, and the door opens.](ideas/replay_attack.png)

**Teams of 3 today, not pairs:** an assistant puts you in a **team of 3**, and gives your team a **radio group** number. Only micro:bits in the same group hear each other, so use yours and nobody else's. **Each of you has your own micro:bit.** Your team has one breadboard with the screen: the other two micro:bits plug into a laptop with the cable, and what would be on their screen shows under **Show serial** instead.

**The rule:** only spy on, and break into, **your own team's** door. Spying on other people's messages without permission is against the law.

**Coming up, at the end:** this week's big project, secret messages: codes a spy can hear but can't read, how to crack them, and how your phone does it for real. First, a warm up, to get you there.

### Start here: a message on their screen
![Wiring diagram: the micro:bit in the Kitronik breakout. 0V to j24 (the screen's GND), 3V to j25 (VCC), pin 19 to j26 (SCL) and pin 20 to j27 (SDA). The screen's pins are in f24 to f27, with the screen lying over the bottom half of the breadboard.](diagrams/oled.png)

1. **Build:** one of you sets up your team's breadboard with just the screen, like Week 2. The other two: just your micro:bit and its cable.
2. **Code:** open [the starter](drivers/hackers.hex) (**Open...**, `hackers.hex`, **Confirm**). Each of you types this on your own micro:bit, with **your team's** group number in `group=`, and your own name in the message:

```python
from microbit import *
import radio
import music
import oled

radio.on()
radio.config(group=7)

while True:
    if button_a.was_pressed():
        radio.send("Hi from Ada!")
    message = radio.receive()
    if message:
        oled.clear()
        oled.text(message, 0, 0)
        oled.show()
        music.pitch(880, 100, pin=None)
```

3. [Send it](#send-it-to-your-microbit), and press **A**: your message pops up on your team's other two micro:bits (on the screen, or under **Show serial**), with a beep!

- **Keep messages short:** 29 letters at most. Longer ones get cut off.
- `radio.receive()` gives back the next message that's arrived, or `None` if there isn't one. Messages wait in a queue until you ask, so the loop doesn't miss them, even while it's beeping.
- **Now the trick:** change your message to `"Hi from"` and someone **else's** name. Does the screen know it wasn't them? Hold that thought.

### Today
Each one opens in a new tab. Go in order: each one builds on the last.

**Warm up:**
1. **[A radio door, and break in](tutorials/w5_radio_door.md):** one of you is the door, one the key fob, and one the spy. Swap jobs each time.
   - **Talk about:** the secret word didn't help. Why not? And your Start here message could say it came from anyone: did the screen know?
2. **[A rolling code](tutorials/w5_rolling_code.md):** how car keys beat the spy.
   - **Talk about:** the spy can't replay an old code, but can it guess the next one? What happens when the door's unplugged?

**This week's big project: secret messages**

Alice wants to send Bob a message, and Eve the spy hears everything. Scramble it with Caesar's code, then be Eve and crack it, then agree a secret key right in front of Eve, the way your phone does.

![Alice and Bob both know the key, shift 3. Alice's MEET AT THE DOOR goes over the radio as PHHW DW WKH GRRU, and Bob turns it back. Eve hears only PHHW DW WKH GRRU.](ideas/alice_bob_eve.png)

3. **[Secret messages, and crack them](tutorials/w5_secret_messages.md):** one of you is Alice, one Bob, and one Eve. Swap, so everyone's Eve once.
   - **Talk about:** Eve tried all 25 keys in a second. Why do real keys need to be enormous?
4. **[End-to-end encryption, and the paint trick](tutorials/w5_key_exchange.md):** agree a secret key while Eve listens.
   - **Talk about:** with end-to-end encryption, even the company carrying your messages can't read them. Who else can't? Who should be able to?

### Last 10 minutes: spot the phish
5. **[Spot the phish, and a family password](tutorials/w5_phishing.md):** six messages: which are crooks?
   - **Talk about:** the best code in the world can't help if a crook tricks you into handing over the key. Set up a family password at home, and never tell anyone what it is.

### More
- **[Change it, and challenges: more spying, more codes](tutorials/w5_challenges.md):** lock out the spy, challenge and answer, crack it by counting, a one-time pad, a password checker, and more.

### Send it to your micro:bit
Try your code in the simulator first (on the right of the editor): it runs your program, and anything it `print`s shows under it (click **Show serial**). It can't light your LEDs or read your parts: it prints what would be on the screen instead. Then plug the USB cable into the micro:bit, in its slot on the breakout, and click **Send to micro:bit**.
- **The first time** (and whenever you swap laptop or micro:bit), follow the steps and pick your micro:bit from the list (like [connecting in MakeCode](../connecting.md)). It's slow the first time, because it puts MicroPython onto your micro:bit.
- **After that,** it goes straight on, and your circuit comes to life. Changed your code? Send it again.
- **Send to micro:bit doesn't work?** Click **Save** instead, and drag the file it downloads onto the **MICROBIT** drive.
### Before you go
- Unplug the USB cables, then put every part back in the kit box, and every micro:bit back where an assistant says, so it's all there next week.
- **Show your family** at pickup: try the spot-the-phish messages on them, and **choose a family password** together. Read [Staying safe](staying_safe.md) with them: more scams to watch for, and where to get help.
- **Carry on at home:** python.microbit.org has no share links. Everything on this week's pages is there to type in again at home (start from [the starter](drivers/hackers.hex)), so copy **your own changes** onto paper before you go. More: [Keeping your projects](../saving.md).

---

[← Week 4](week_4.md) · [All weeks](students.md) · [Week 6 →](week_6.md)
