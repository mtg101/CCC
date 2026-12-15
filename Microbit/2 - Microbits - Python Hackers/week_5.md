# micro:bits: Python Hackers
## Week 5: Radio Spies and Secret Codes
Week 5 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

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
2. **Code:** every pair types this, with **your team's** group number in `set_group`, and your own names in the message:

```python
radio.set_group(7)
OLED.init(128, 64)

def on_button_pressed_a():
    radio.send_string("Hi from Ada!")
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_received_string(receivedString):
    OLED.write_string_new_line(receivedString)
    music.play_tone(880, 100)
radio.on_received_string(on_received_string)
```

3. [Download it](#download-it-to-your-microbit), and press **A**: your message pops up on **every other** screen in your team, with a beep!

- **Keep messages short:** 19 letters at most. Longer ones get cut off.
- `on_received_string` is a function that the radio **calls for you** whenever a message arrives, with the message inside `receivedString`.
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

### Download it to your micro:bit
**The simulator can't show the screen or the sensors,** so download after every change today. Then plug the USB cable into the micro:bit, in its slot on the breakout, and click **Download**.
- **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps, click your micro:bit in the list, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
- **After that,** **Download** puts it straight on, and your circuit comes to life. Changed your code? Download it again.

### Before you go
- Unplug the USB cable, then put every part back in the kit box, so it's all there next week.
- **Show your family** at pickup: try the spot-the-phish messages on them, and **choose a family password** together.
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, or copy the **link** onto paper. It opens in MakeCode at home, no account needed. More: [Keeping your projects](../saving.md).

---

[← Week 4](week_4.md) · [All weeks](students.md) · [Week 6 →](week_6.md)
