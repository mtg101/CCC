# micro:bits: Python Hackers
## Week 3: Remote Control Hacking
Week 3 of 6. The micro:bit Python editor (where we write the code): https://python.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-hack-3](https://mtg101.github.io/CCC/mb-hack-3)** ([TV version](https://mtg101.github.io/CCC/mb-hack-3/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

**Asking for help?** Say what you're trying to do and what happens instead, like "the screen shows a code when I press 1 on the remote, but nothing when I press 2", not just "it's broken".

A TV remote talks to the TV with flashes of **infrared** light: a colour too red for our eyes to see. Every button sends its own pattern of flashes, a **code**. Today you build a receiver that reads those codes, make the remote control your micro:bit, then turn your micro:bit into a remote of its own, and copy any remote you like. That's hacking in both senses: finding out how something really works, then making it do something new.

**The rule:** only ever control your own gadgets, and the next pair's if they say yes. The classroom's big TV only at the end, all together, when the teacher says so (the school lets us). Never anyone else's at home.

**Coming up, at the end:** this week's big project: copy any remote's buttons, then hack the classroom TV, all together. First, a warm up, to get you there.

### Start here: read the remote
1. **Build:** take the buttons out, and leave the screen in **f24** to **f27**. Lots of parts need power now, and the breakout has only one 3V pin, so power goes along the lines: **3V** → the top **+ line**, **0V** → the top **− line**. Then the screen takes its power from the lines: the **+ line** → **j25** (VCC), and **j24** (GND) → the **− line**. Pins **19** → **j26** and **20** → **j27**, as before.

   ![Step 1 of 3: 3V to the top plus line, 0V to the top minus line. The screen stays in f24 to f27: the plus line to j25, j24 to the minus line, pin 19 to j26 and pin 20 to j27.](diagrams/ir_oled_step1.png)

2. **The receiver:** the small black part with a bump (a dome). Push its three legs into **f12**, **f13** and **f14**, the dome facing out. Looking at the dome, the legs are **OUT, GND, VCC**. Pin **8** → **j12** (OUT), **j13** (GND) → the **− line**, and the **+ line** → **j14** (VCC).

   ![Step 2 of 3: the infrared receiver standing in f12 to f14 (OUT, GND, VCC): pin 8 to j12, j13 to the minus line, and the plus line to j14. The power and screen wires are faded: they're already in.](diagrams/ir_oled_step2.png)

3. **Code:** open [the starter](drivers/hackers.hex) (**Open...**, pick `hackers.hex`, **Confirm**: [like last week](week_2.md#start-here-say-hello)). This week's driver is `ir`: it times the remote's flashes in millionths of a second (like your distance driver times an echo), and turns them into a code. Then:

```python
from microbit import *
import oled
import ir

while True:
    code = ir.receive()
    if code:
        oled.clear()
        oled.text(code, 0, 0)
        oled.show()
```

4. [Send it](#send-it-to-your-microbit), point the remote at the receiver, and press a button. A code appears, like `0x00FF30CF`! Press another: a different code.
5. **Write down the code for each button** on paper, in a table: you need them later.

- Every code is a number written in **hexadecimal** (`0x` at the start): counting in 16s, with A to F for 10 to 15. Computers like it because it's short.
- **See the invisible:** ask an assistant to point their phone's camera at the end of the remote, and press a button. On the phone's screen, it flashes purple! Cameras can see a little infrared; your eyes can't. (Just look: no photos.)
- `ir.receive()` listens for a tenth of a second. It gives back the code it heard, or `None` (nothing) if no code came. `if code:` is only true when there's a code, so the screen only changes when you press a button.

### Today
Each one opens in a new tab. Go in order: each one builds on the last.

**Warm up:**
1. **[The remote controls your micro:bit](tutorials/w3_remote_controls.md):** every button has a number. Make them do something nobody built the remote for.
   - **Talk about:** that's hacking in the good sense: making a thing do something it wasn't built for. What else could a spare remote control?
2. **[Be the remote](tutorials/w3_be_the_remote.md):** an infrared LED turns your micro:bit into a remote control. Point it at the next pair's receiver.
   - **Talk about:** how does their micro:bit know it's a real remote? (Hold that thought.)

**This week's big project: record and replay**

Copy any button of any remote, without ever knowing its code: record its flashes, then play them back. Then, at the end, the whole class hacks the classroom's big TV.

![Record: the remote sends its code, 0x00FF30CF, and your micro:bit's receiver remembers it. Replay: your micro:bit's infrared LED sends the same code to the next pair's micro:bit, which can't tell the copy from the real remote.](ideas/record_replay.png)

3. **[Record and replay](tutorials/w3_record_replay.md):** copy a button, and replay it at the next pair's receiver: a **replay attack**.
   - **Talk about:** [why is this hacking?](tutorials/w3_record_replay.md#why-is-this-hacking) A remote has no secret, so a copy **is** the remote. Fine for a TV, but what if it opened a door?
4. **Hack the classroom TV, all together:** at the end, the teacher brings the TV's own remote. Record its mute button, walk up to the TV, press **B**... [what happens, and why it works](tutorials/w3_record_replay.md#the-big-one-the-classroom-tv).
   - **Talk about:** the rule. The school said yes, so it's allowed: only mute or volume, and only with the teacher. Why never a TV at a friend's house, or in a shop?

### More
- **[Change it, and challenges: more remote hacking](tutorials/w3_challenges.md):** remote-controlled lights, a learning remote, an infrared tripwire, infrared chat, what blocks infrared, and more.

### Send it to your micro:bit
Try your code in the simulator first (on the right of the editor): it runs your program, and anything it `print`s shows under it (click **Show serial**). It can't light your LEDs or read your parts: it prints what would be on the screen instead. Then plug the USB cable into the micro:bit, in its slot on the breakout, and click **Send to micro:bit**.
- **The first time** (and whenever you swap laptop or micro:bit), follow the steps and pick your micro:bit from the list (like [connecting in MakeCode](../connecting.md)). It's slow the first time, because it puts MicroPython onto your micro:bit.
- **After that,** it goes straight on, and your circuit comes to life. Changed your code? Send it again.
- **Send to micro:bit doesn't work?** Click **Save** instead, and drag the file it downloads onto the **MICROBIT** drive.
### Before you go
- Unplug the USB cable, then put every part back in the kit box (the remote too!), so it's all there next week. Keep your paper with the remote's codes in the box.
- **Show your family** at pickup: tell them how a remote really works, and what a replay attack is.
- **Carry on at home:** python.microbit.org has no share links. Everything on this week's pages is there to type in again at home (start from [the starter](drivers/hackers.hex)), so copy **your own changes** onto paper before you go. More: [Keeping your projects](../saving.md).

---

[← Week 2](week_2.md) · [All weeks](students.md) · [Week 4 →](week_4.md)
