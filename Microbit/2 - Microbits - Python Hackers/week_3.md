# micro:bits: Python Hackers
## Week 3: Remote Control Hacking
Week 3 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-hack-3](https://mtg101.github.io/CCC/mb-hack-3)** ([TV version](https://mtg101.github.io/CCC/mb-hack-3/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

**Asking for help?** Say what you're trying to do and what happens instead, like "the screen shows a code when I press 1 on the remote, but nothing when I press 2", not just "it's broken".

A TV remote talks to the TV with flashes of **infrared** light: a colour too red for our eyes to see. Every button sends its own pattern of flashes, a **code**. Today you build a receiver that reads those codes, make the remote control your micro:bit, then turn your micro:bit into a remote of its own, and copy any remote you like. That's hacking in both senses: finding out how something really works, then making it do something new.

![Record: the remote sends its code, 0x00FF30CF, and your micro:bit's receiver remembers it. Replay: your micro:bit's infrared LED sends the same code to your partner's micro:bit, which can't tell the copy from the real remote.](ideas/record_replay.png)

**The rule:** only ever control your own gadgets, and your partner's if they say yes. Never the classroom's TV or projector, or anyone else's at home.

### Start here: read the remote
1. **Build:** take the buttons out, and leave the screen in **f24** to **f27**. Lots of parts need power now, and the breakout has only one 3V pin, so power goes along the lines: **3V** → the top **+ line**, **0V** → the top **− line**. Then the screen takes its power from the lines: the **+ line** → **j25** (VCC), and **j24** (GND) → the **− line**. Pins **19** → **j26** and **20** → **j27**, as before.

   ![Step 1 of 3: 3V to the top plus line, 0V to the top minus line. The screen stays in f24 to f27: the plus line to j25, j24 to the minus line, pin 19 to j26 and pin 20 to j27.](diagrams/ir_oled_step1.png)

2. **The receiver:** the small black part with a bump (a dome). Push its three legs into **f12**, **f13** and **f14**, the dome facing out. Looking at the dome, the legs are **OUT, GND, VCC**. Pin **8** → **j12** (OUT), **j13** (GND) → the **− line**, and the **+ line** → **j14** (VCC).

   ![Step 2 of 3: the infrared receiver standing in f12 to f14 (OUT, GND, VCC): pin 8 to j12, j13 to the minus line, and the plus line to j14. The power and screen wires are faded: they're already in.](diagrams/ir_oled_step2.png)

3. **Code:** click **Extensions**, search **ir**, and add **makerbit-ir-receiver**. Add **SSD1306_OLED** too. Then:

```python
makerbit.connect_ir_receiver(DigitalPin.P8, IrProtocol.NEC)
OLED.init(128, 64)

def on_ir_datagram():
    OLED.write_string_new_line(makerbit.ir_datagram())
makerbit.on_ir_datagram(on_ir_datagram)
```

4. [Download it](#download-it-to-your-microbit), point the remote at the receiver, and press a button. A code appears, like `0x00FF30CF`! Press another: a different code.
5. **Write down the code for each button** on paper, in a table: you need them later.

- Every code is a number written in **hexadecimal** (`0x` at the start): counting in 16s, with A to F for 10 to 15. Computers like it because it's short.
- **See the invisible:** ask an assistant to point their phone's camera at the end of the remote, and press a button. On the phone's screen, it flashes purple! Cameras can see a little infrared; your eyes can't. (Just look: no photos.)
- (If MakeCode writes a name a bit differently, trust MakeCode: type `makerbit.` and pick from the list. Click **Blocks** to see it as blocks too.)

### Today
Each one opens in a new tab.
1. **[The remote controls your micro:bit](tutorials/w3_remote_controls.md):** every button has a number. Make them do something nobody built the remote for.
2. **[Be the remote](tutorials/w3_be_the_remote.md):** an infrared LED turns your micro:bit into a remote control.
3. **[Record and replay](tutorials/w3_record_replay.md):** copy any button without knowing its code: a **replay attack**. Why is that hacking?

### More
- **[Change it, and challenges: more remote hacking](tutorials/w3_challenges.md):** remote-controlled lights, a learning remote, an infrared tripwire, infrared chat, what blocks infrared, and more.

### Download it to your micro:bit
**The simulator can't show the screen or the sensors,** so download after every change today. Then plug the USB cable into the micro:bit, in its slot on the breakout, and click **Download**.
- **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps, click your micro:bit in the list, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
- **After that,** **Download** puts it straight on, and your circuit comes to life. Changed your code? Download it again.

### Before you go
- Unplug the USB cable, then put every part back in the kit box (the remote too!), so it's all there next week. Keep your paper with the remote's codes in the box.
- **Show your family** at pickup: tell them how a remote really works, and what a replay attack is.
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, or copy the **link** onto paper. It opens in MakeCode at home, no account needed. More: [Keeping your projects](../saving.md).

---

[← Week 2](week_2.md) · [All weeks](students.md) · [Week 4 →](week_4.md)
