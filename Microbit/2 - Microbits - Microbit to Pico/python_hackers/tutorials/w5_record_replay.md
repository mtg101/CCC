# Week 5 · micro:bits: Python Hackers
## Record and replay
The Python editor: https://python.microbit.org/

![Record: the light strip's remote sends its ON code, 0x00F7C03F, and your micro:bit's receiver remembers it. Replay: your micro:bit's infrared LED sends the same code to your light strip, which switches on: it can't tell the copy from the real remote.](../../ideas/record_replay.png)

Why type the codes in? Let the micro:bit **record** the flashes it sees, and **replay** them on **B**. It doesn't even try to read the code: it just times every flash and every gap, like copying a song by ear without knowing what the words mean.

```python
from microbit import *
import oled
import ir

heard = None

while True:
    flashes = ir.record()
    if flashes:
        heard = flashes
        print(flashes)
        oled.clear()
        oled.text("Recorded " + str(len(flashes)), 0, 0)
        oled.show()
    if button_b.was_pressed() and heard:
        ir.replay(heard)
        oled.text("Sent it again!", 0, 10)
        oled.show()
```

Switch the light strip **off**. Point the strip's remote at your breadboard and press **ON** (the strip comes on: switch it off again with **OFF**, holding your hand over your breadboard's receiver so it doesn't record that one too). Now point your breadboard's infrared LED at the strip's receiver box and press **B**: the strip comes on. It's a copy of the remote, and you never had to know what the code was. This is a **replay attack**.

- `flashes` is a **list** of times, in microseconds: flash, gap, flash, gap... The screen shows how many it timed (`len(flashes)`: 67 for the light strip's remote). Leave the cable in and click **Show serial** to see them all. Your remote's start with about 9000 and 4500: the long flash and gap at the start of every code.
- **It copies any remote,** even one that speaks a code "language" (a **protocol**) `ir.receive()` can't read (it reads three: NEC, Samsung's and Sony's): it copies the flashes, not the meaning.

### A light show: record lots of buttons
A real **learning remote** remembers lots of buttons. Keep them all in a **list**: every new recording goes on the end with `append`, and **A** plays them all back, one a second, like the remote's buttons pressed by a ghost.

```python
from microbit import *
import oled
import ir

recorded = []

while True:
    flashes = ir.record()
    if flashes:
        recorded.append(flashes)
        oled.clear()
        oled.text("Recorded " + str(len(recorded)), 0, 0)
        oled.show()
    if button_a.was_pressed():
        oled.text("Light show!", 0, 10)
        oled.show()
        for flashes in recorded:
            ir.replay(flashes)
            sleep(1000)
    if button_b.was_pressed():
        recorded = []
        oled.clear()
        oled.text("Forgotten", 0, 0)
        oled.show()
```

1. Point the strip's remote at your breadboard and press a few buttons, in the order you want: **ON**, red, green, blue, brighter, **OFF**... The screen counts them.
2. Point your breadboard at the strip's receiver and press **A**: your light show plays. **B** forgets them all, to start again.
3. **Change it:** make it faster or slower (`sleep`), play it backwards (`for flashes in reversed(recorded):`), or play it three times.

- `recorded` is a **list of lists**: each recording is a list of times, and `recorded` holds them all.
- Every recording takes up the micro:bit's memory. Fifteen or so is fine; hundreds won't fit.

### The big one: the classroom TV
At the end of the class, all together, the teacher brings the remote for the classroom's big TV. (Only then, and only with the teacher: it's the school's TV, and they've said yes.)
1. A pair runs the first program on this page (record and replay) and records the TV remote's **mute** button (or volume down). Check the screen says **Recorded**.
2. Walk up to the TV, hold the breadboard close to the TV's front (the infrared LED doesn't reach far), and press **B**.
3. The TV mutes. It obeyed a micro:bit, a few wires and a 30p light: it can't tell your copy from its own remote.

Only mute or volume: never the power (it can take a while to come back) or the input (the class's screen disappears).

**Does the Start here program show the TV's code?** Only if the TV speaks one of the three protocols `ir.receive()` reads: **NEC** (LG's TVs, and most cheap remotes), Samsung's, or Sony's (the code says which: `SAMSUNG 0x...`, `SONY 0x...`). Other makers have their own. Recording works anyway, because it copies the flashes, not the code.

### Why is this hacking?
- **A remote has no secret.** Anything that sends the same flashes **is** the remote, as far as the TV knows. Nobody minds for a TV: you have to be in the room, and the worst you can do is change the channel.
- **So anyone can build their own remote,** and that's allowed, for your own things: a new one when the old one's lost, one remote for the TV and the speaker together, a remote with big buttons for a grandparent, or the phone apps that work as a remote (some phones have an infrared LED built in). It's why remote codes are written up online for anyone to use.
- **Names and numbers get copied too.** A message can say it's from your mum, or your bank's number can show up on the phone, and it's a crook: like your copy of the remote, the name proves nothing. If it asks for money, a password or a secret, check another way: ring them on the number you already have. (Week 6: [spot the phish](w6_phishing.md), and a family password.)
- **But a door is different.** Some early car key fobs used infrared, and crooks recorded them and played them back, just like you did. Next, you'll do the same attack by radio, which goes through walls, on a robot: [hijack the robot](w5_hijack_the_robot.md), and how real car keys beat it.
- **Infrared is everywhere:** remotes, air conditioning, the beams across lift doors and in shop doorways, hand dryers and taps that see your hands, night-vision cameras, and the face scanner on some phones (it shines dots of infrared you can't see).

---

Done? Go back to the tab with [Week 5's page](../week_5.md) for the next one: [hijack the robot](w5_hijack_the_robot.md).
