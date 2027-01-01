# micro:bits: Python Hackers
## Week 5: Remote Control Hacking
Week 5 of 6. The micro:bit Python editor (where we write the code): https://python.microbit.org/

> **Parked (1 January 2027):** this was Week 5 of Python Hackers, which became [micro:bit to Pico](../README.md) without it. Kept as it was, in no course now: see [what's parked](README.md).

How every class works, and Python and breadboard tips: [the course page](../README.md#for-students-how-weeks-1-and-2-work).

**Asking for help?** Say what you're trying to do and what happens instead, like "the screen shows a code when I press ON on the remote, but nothing when I press OFF", not just "it's broken".

A TV remote talks to the TV with flashes of **infrared** light: a colour too red for our eyes to see. Every button sends its own pattern of flashes, a **code**. Each pair has a light strip that comes with its own little remote. Today you build a receiver that reads that remote's codes, turn your micro:bit into a remote of its own, and copy the remote's buttons. Then the same trick by radio: you hijack a robot. That's hacking in both senses: finding out how something really works, then making it do something new, and finding the holes so they can be fixed.

**The rule:** only ever control your own gadgets (your light strip, your robot), and another pair's if they say yes. The classroom's big TV only at the end, all together, when the teacher says so (the school lets us). Never anyone else's at home.

**Coming up:** this week's big project, replay attacks: copy the light strip's remote without knowing its code, then hijack another pair's robot (with their yes) by copying its radio remote, and stop it happening. Then, at the end, hack the classroom TV, all together. First, a warm up, to get you there.

### Start here: read the remote

**You need:** a [USB light strip with its remote](BOM.md#6-infrared), an [infrared receiver](BOM.md#6-infrared), the [screen](BOM.md#4-the-screen), and [jumper wires](BOM.md#1-the-board-and-wires). Each part links to where to buy one, to build it at home.
1. **Plug in your light strip:** its USB plug goes into the laptop's other USB port. Try its remote: **ON**, **OFF**, a colour. The little black box on its cable is the strip's own infrared receiver.
2. **Build:** take the buttons out, and leave the screen in **f24** to **f27**. Lots of parts need power now, and the breakout has only one 3V pin, so power goes along the lines: **3V** → the top **+ line**, **0V** → the top **− line**. Then the screen takes its power from the lines: the **+ line** → **j25** (VCC), and **j24** (GND) → the **− line**. Pins **19** → **j26** and **20** → **j27**, as before.

   ![Step 1 of 3: 3V to the top plus line, 0V to the top minus line, and the screen, still in f24 to f27, takes its power from them: the plus line to j25, j24 to the minus line. Pin 19 to j26 and pin 20 to j27 are faded: they're already in.](../diagrams/ir_oled_step1.png)

3. **The receiver:** the small black part with a bump (a dome). Push its three legs into **f12**, **f13** and **f14**, the dome facing out. Looking at the dome, the legs are **OUT, GND, VCC**. Pin **8** → **j12** (OUT), **j13** (GND) → the **− line**, and the **+ line** → **j14** (VCC).

   ![Step 2 of 3: the infrared receiver standing in f12 to f14 (OUT, GND, VCC): pin 8 to j12, j13 to the minus line, and the plus line to j14. The power and screen wires are faded: they're already in.](../diagrams/ir_oled_step2.png)

4. **Code:** open [the starter](../drivers/hackers.hex) (**Home**, **Import**, pick `hackers.hex`: [like Week 2](../week_2.md#start-here-say-hello)). This week's driver is `ir`: it times the remote's flashes in millionths of a second (like the robot's distance sensor times an echo, in Week 3), and turns them into a code. Then:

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

5. [Send it](#send-it-to-your-microbit), point the light strip's remote at **your breadboard's** receiver, and press **ON**. A code appears, like `0x00F7C03F`! Press another button: a different code.
6. **Write down the code for each button** on paper, in a table (**ON** and **OFF** at least, and a few colours): you need them later.

- Every code is a number written in **hexadecimal** (`0x` at the start): counting in 16s, with A to F for 10 to 15. Computers like it because it's short.
- **See the invisible:** ask an assistant to point their phone's camera at the end of the strip's remote, and press a button. On the phone's screen, it flashes purple! Cameras can see a little infrared; your eyes can't. (Just look: no photos.)
- `ir.receive()` listens for a tenth of a second. It gives back the code it heard, or `None` (nothing) if no code came. `if code:` is only true when there's a code, so the screen only changes when you press a button.

### Today
Each one opens in a new tab. Go in order: each one builds on the last.

**Warm up:**
1. **[The remote controls your micro:bit](tutorials/w5_remote_controls.md):** every button has a number. Make them do something nobody built the remote for.
   - **Talk about:** that's hacking in the good sense: making a thing do something it wasn't built for. What else could a spare remote control?
2. **[Be the remote](tutorials/w5_be_the_remote.md):** an infrared LED turns your micro:bit into a remote control. Switch your light strip on and off with **A** and **B**.
   - **Talk about:** how does the light strip know it's a real remote? (Hold that thought.)

**This week's big project: replay attacks**

Copy any button of any remote, without ever knowing its code: record its flashes, then play them back. Then do the same to a robot's radio remote, and fix it the way car keys do.

![Record: the light strip's remote sends its ON code, 0x00F7C03F, and your micro:bit's receiver remembers it. Replay: your micro:bit's infrared LED sends the same code to your light strip, which switches on: it can't tell the copy from the real remote.](../ideas/record_replay.png)

3. **[Record and replay](tutorials/w5_record_replay.md):** copy the **ON** button, and switch your strip on without its remote: a **replay attack**.
   - **Talk about:** [why is this hacking?](tutorials/w5_record_replay.md#why-is-this-hacking) A remote has no secret, so a copy **is** the remote. Fine for a TV, but what if it opened a door? And if a remote can be copied, so can the name on a message, or the number on a phone call: how would you know it's really your mum?
4. **[Hijack the robot](tutorials/w5_hijack_the_robot.md):** with another pair (an assistant says which). One pair drives its robot by radio; the other pair is Eve, the spy, who copies the remote's message and drives it away. Then swap.
   - **Talk about:** the secret word didn't help. Why not? What else do you open or start with a radio button?

![A replay attack: the robot's remote sends F, and the robot drives forward. Eve, the spy, hears it and copies it, then sends the same message herself, and the robot drives off again.](../ideas/replay_attack.png)

5. **[A rolling code](tutorials/w5_rolling_code.md):** how car keys beat the spy.
   - **Talk about:** Eve can't replay an old code, but can she guess the next one?

### Last 5 minutes, all together: hack the classroom TV
6. At the end, the teacher brings the TV's own remote. Record its mute button, walk up to the TV, press **B**... [what happens, and why it works](tutorials/w5_record_replay.md#the-big-one-the-classroom-tv).
   - **Talk about:** the rule. The school said yes, so it's allowed: only mute or volume, and only with the teacher. Why never a TV at a friend's house, or in a shop?

### More
- **[A light show](tutorials/w5_record_replay.md#a-light-show-record-lots-of-buttons):** record lots of the strip's buttons, and your micro:bit plays them back as a show.
- **[Change it, and challenges: more remote hacking](tutorials/w5_challenges.md):** lock out the spy, a secret formula, challenge and answer, a tilt remote, an infrared tripwire, infrared chat, what blocks infrared, and more.

### Send it to your micro:bit
Try your code in the simulator first (on the right of the editor): it runs your program, and anything it `print`s shows under it (click **Show serial**). It can't light your LEDs or read your parts: it prints what would be on the screen instead. Then plug the USB cable into the micro:bit, in its slot on the breakout, and click **Send to micro:bit**.
- **The first time** (and whenever you swap laptop or micro:bit), follow the steps and pick your micro:bit from the list (like [connecting in MakeCode](../../connecting.md)). It's slow the first time, because it puts MicroPython onto your micro:bit.
- **After that,** it goes straight on, and your circuit comes to life. Changed your code? Send it again.
- **Send to micro:bit doesn't work?** Click **Save** instead, and drag the file it downloads onto the **MICROBIT** drive.
### Before you go
- Robot switched off, your micro:bit out of it, and both back where an assistant says. Unplug the USB cables, then put every part back in the kit box (the light strip and its remote too!), so it's all there next week.
- **Show your family** at pickup: tell them how a remote really works, what a replay attack is, and how car keys stop one.
- **Carry on at home: take your code home as a QR code.** In the editor, click in your code and press **Ctrl+A**, then **Ctrl+C**. Open **[mtg101.github.io/CCC/code](https://mtg101.github.io/CCC/code)**, paste it in (**Ctrl+V**), click **Make the QR code**, and scan it with a phone (your family's, at pickup). Your code is inside the link: nothing is uploaded. At home, the page tells you to start from [the starter](../drivers/hackers.hex), for the drivers. [Step by step](../../saving.md#the-microbit-python-editor-pythonmicrobitorg-take-your-code-home).

### For families
- **What we did:** Your child learned how remote controls work by reading, recording and replaying one (a replay attack), then hijacked a robot by radio and stopped the hijackers with a rolling code, the way car keys do. Always with permission: only our own kit.
- **At home:** Open the link from the QR code your child made at pickup (send it from the phone to a computer): it shows the program, and how to put it into [python.microbit.org](https://python.microbit.org/), where it runs in the simulator, no micro:bit needed.
- **Want to buy the kit to try at home?**
  - **A micro:bit:** the **micro:bit V2 Go** kit (the micro:bit, a USB cable and a battery pack), about £18 plus postage, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack).
  - **The infrared parts:** [section 6](BOM.md#6-infrared) of our shopping list.

---

[← Week 4](week_4.md) · [All the parked weeks](README.md) · [Week 6 →](week_6.md)
