# micro:bits: Python Hackers
## Week 4: Alarms, Locks and Safes
Week 4 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-hack-4](https://mtg101.github.io/CCC/mb-hack-4)** ([TV version](https://mtg101.github.io/CCC/mb-hack-4/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

**Asking for help?** Say what you're trying to do and what happens instead, like "my card turns the alarm on, but taking the magnet away doesn't set it off", not just "it's broken".

Last week you hacked remote controls. Now you're **white-hat hackers** for real: the people who find out how buildings, money and computers get broken into, so they can be kept safe, and who try to break in themselves (with permission!) to find the holes first. Today: crack a safe, see how a real lock is picked, then build a door with a card reader and a burglar alarm that logs everything, and find out how to fool it.

**The one rule of lock picking, and of hacking:** only ever pick a lock you own, or one the owner has said you can. Computers are the same: only ever try to break into your own, or one you've been asked to test. Breaking into anyone else's is a crime, even "just to see".

### Start here: a safe
![The safe in the simulator: A, B, B, A pressed, each letter shown in turn, then a tick: it's open.](images/week_4/safe.gif)

No wiring: the micro:bit's own buttons are the keypad. The secret code is four presses of **A** and **B**:

```python
secret = "ABBA"
typed = ""

def press(letter):
    global typed
    typed = typed + letter
    basic.show_string(letter)
    basic.clear_screen()
    if len(typed) == len(secret):
        if typed == secret:
            basic.show_icon(IconNames.YES)
            music.play_tone(1047, 500)
        else:
            basic.show_icon(IconNames.NO)
            music.play_tone(131, 500)
        typed = ""
        basic.pause(1000)
        basic.clear_screen()

def on_button_pressed_a():
    press("A")
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    press("B")
input.on_button_pressed(Button.B, on_button_pressed_b)
```

[Download it](#download-it-to-your-microbit), and type **A, B, B, A**: a tick! Type anything else: a cross.

- `typed` collects the presses. When it's as long as the secret, the safe checks it, then empties `typed` for the next try.
- `len()` is how long a string is: `len("ABBA")` is 4.

### Today
Each one opens in a new tab.
1. **[Crack your partner's safe](tutorials/w4_crack_the_safe.md):** brute force, and how long a password needs to be.
2. **[What's my card's number?](tutorials/w4_card_number.md)** Wire up a card reader, and read your card and key fob.
3. **[A door with an audit trail](tutorials/w4_audit_trail.md):** only the cards on the list get in, and a log of every swipe.
4. **[Add a burglar alarm, and test it](tutorials/w4_burglar_alarm.md):** a motion sensor and a door sensor, step by step, then a test table.
5. **[Fool the sensors](tutorials/w4_fool_the_sensors.md):** how real alarms, and websites, get fooled.

### Watch: how a real lock is picked
Your teacher shows you a see-through lock, between the safe and the card reader. Read along: **[how a real lock is picked](tutorials/w4_lock_picking.md)**.

### Talk about it
**[Why keep a log?](tutorials/w4_why_keep_a_log.md)** A burglar or the cat, a fire register, a lost card, and who should read it.

### More
- **[Change it, and challenges: better locks, better alarms](tutorials/w4_challenges.md):** lock them out, a leaky safe, time to leave, two-factor, a tripwire, a robot burglar, and more.

### Download it to your micro:bit
The simulator can run the safe, but not the card reader, the screen or the sensors: download after every change. Then plug the USB cable into the micro:bit, in its slot on the breakout, and click **Download**.
- **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps, click your micro:bit in the list, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
- **After that,** **Download** puts it straight on, and your circuit comes to life. Changed your code? Download it again.

### Before you go
- Unplug the USB cable, then put every part back in the kit box (count the cards and fobs, and the magnet!), so it's all there next week. Keep your paper with the card numbers in the box too.
- **Show your family** at pickup: let them try to crack your safe, and tell them what a log is for.
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, or copy the **link** onto paper. It opens in MakeCode at home, no account needed. More: [Keeping your projects](../saving.md).

---

[← Week 3](week_3.md) · [All weeks](students.md) · [Week 5 →](week_5.md)
