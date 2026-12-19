# micro:bits: Python Hackers
## Week 5: Radio Spies and Secret Codes
Week 5 of 6. The micro:bit Python editor (where we write the code): https://python.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-hack-5](https://mtg101.github.io/CCC/mb-hack-5)** ([TV version](https://mtg101.github.io/CCC/mb-hack-5/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

**Asking for help?** Say what you're trying to do and what happens instead, like "our key fob opens the door, but when the spy replays it nothing happens", not just "it's broken".

Car key fobs, garage doors, wireless doorbells and contactless cards all send radio messages. But radio is like shouting across a room: **anyone** nearby can hear. In Week 3 you recorded a remote control's code and played it back. Radio's the same, but it goes through walls. Today your team builds a radio door, then spies on it, breaks in, and makes it harder to break. Then: how to send messages the spy can hear, but can't read.

![A replay attack: the key fob sends open swordfish to the door. Eve, the spy, hears it and copies it, then sends the same message herself, and the door opens.](ideas/replay_attack.png)

**Your team:** an assistant puts you in a team of **3 pairs** (or 2 pairs and a spare micro:bit), and gives your team a **radio group** number. Only micro:bits in the same group hear each other, so use yours and nobody else's.

**The rule:** only spy on, and break into, **your own team's** door. Spying on other people's messages without permission is against the law.

### Start here: a message on their screen
![Wiring diagram: the micro:bit in the Kitronik breakout. 0V to j24 (the screen's GND), 3V to j25 (VCC), pin 19 to j26 (SCL) and pin 20 to j27 (SDA). The screen's pins are in f24 to f27, with the screen lying over the bottom half of the breadboard.](diagrams/oled.png)

1. **Build:** just the screen, like Week 2.
2. **Code:** open [the starter](drivers/hackers.hex) (**Open...**, `hackers.hex`, **Confirm**). Every pair types this, with **your team's** group number in `group=`, and your own names in the message:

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

3. [Send it](#send-it-to-your-microbit), and press **A**: your message pops up on **every other** screen in your team, with a beep!

- **Keep messages short:** 29 letters at most. Longer ones get cut off.
- `radio.receive()` gives back the next message that's arrived, or `None` if there isn't one. Messages wait in a queue until you ask, so the loop doesn't miss them, even while it's beeping.
- **Now the trick:** change your message to `"Hi from"` and someone **else's** name. Does the screen know it wasn't them? Hold that thought.

### Today
Each one opens in a new tab.
1. **[A radio door, and break in](tutorials/w5_radio_door.md):** a door, a key fob and a spy. Swap jobs each time.
2. **[A rolling code](tutorials/w5_rolling_code.md):** how car keys beat the spy.
3. **[Secret messages, and crack them](tutorials/w5_secret_messages.md):** Alice, Bob and Eve, and Caesar's code.
4. **[End-to-end encryption, and the paint trick](tutorials/w5_key_exchange.md):** agree a secret key while Eve listens.
5. **[Spot the phish, and a family password](tutorials/w5_phishing.md):** six messages: which are crooks?

### More
- **[Change it, and challenges: more spying, more codes](tutorials/w5_challenges.md):** lock out the spy, challenge and answer, crack it by counting, a one-time pad, a password checker, and more.

### Send it to your micro:bit
Try your code in the simulator first (on the right of the editor): it runs your program, and anything it `print`s shows under it (click **Show serial**). It can't light your LEDs or read your parts: it prints what would be on the screen instead. Then plug the USB cable into the micro:bit, in its slot on the breakout, and click **Send to micro:bit**.
- **The first time** (and whenever you swap laptop or micro:bit), follow the steps and pick your micro:bit from the list (like [connecting in MakeCode](../connecting.md)). It's slow the first time, because it puts MicroPython onto your micro:bit.
- **After that,** it goes straight on, and your circuit comes to life. Changed your code? Send it again.
- **Send to micro:bit doesn't work?** Click **Save** instead, and drag the file it downloads onto the **MICROBIT** drive.
### Before you go
- Unplug the USB cable, then put every part back in the kit box, so it's all there next week.
- **Show your family** at pickup: try the spot-the-phish messages on them, and **choose a family password** together.
- **Carry on at home:** python.microbit.org has no share links. Everything on this week's pages is there to type in again at home (start from [the starter](drivers/hackers.hex)), so copy **your own changes** onto paper before you go. More: [Keeping your projects](../saving.md).

---

[← Week 4](week_4.md) · [All weeks](students.md) · [Week 6 →](week_6.md)
