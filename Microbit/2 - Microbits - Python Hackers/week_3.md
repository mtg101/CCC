# micro:bits: Python Hackers
## Week 3: Remote Control Hacking
Week 3 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-hack-3](https://mtg101.github.io/CCC/mb-hack-3)** ([TV version](https://mtg101.github.io/CCC/mb-hack-3/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

**Asking for help?** Say what you're trying to do and what happens instead, like "the screen shows a code when I press 1 on the remote, but nothing when I press 2", not just "it's broken".

A TV remote talks to the TV with flashes of **infrared** light: a colour too red for our eyes to see. Every button sends its own pattern of flashes, a **code**. Today you build a receiver that reads those codes, make the remote control your micro:bit, then turn your micro:bit into a remote of its own, and copy any remote you like. That's hacking in both senses: finding out how something really works, then making it do something new.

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

### Then: the remote controls your micro:bit
Each code has a **button number** inside it too. Swap `on_ir_datagram` for this:

```python
def on_ir_datagram():
    button = makerbit.ir_button()
    OLED.clear()
    OLED.write_string_new_line("Button " + str(button))
    if button == 48:
        basic.show_icon(IconNames.HAPPY)
    elif button == 24:
        basic.show_icon(IconNames.SAD)
    else:
        basic.clear_screen()
makerbit.on_ir_datagram(on_ir_datagram)
```

- Press each button and write its **number** next to its code. Then change 48 and 24 to two of **your** remote's numbers.
- Now your remote controls a gadget nobody built it for. Make it do something better than faces: music, a counter, your name.

### Then: be the remote
The other part on your breadboard is an **infrared LED**: it looks like a normal LED, but its light is invisible.

1. **Build:** its long leg in **h3**, short leg in **h4**. Pin **0** → **j3**, and a resistor from your box (220 Ω, red, red, brown, like Week 1's) from **i4** → the **− line**. Like Week 1's LED.

   ![Step 3 of 3: the infrared LED with its long leg in h3 and short leg in h4, pin 0 to j3, and a 220 ohm resistor from i4 to the minus line.](diagrams/ir_oled_step3.png)

2. **Code:** add the **makerbit-ir-transmitter** extension too. Then add this, with a code from **your** table:

```python
makerbit.connect_ir_sender_led(AnalogPin.P0)

def on_button_pressed_a():
    makerbit.send_ir_datagram("0x00FF30CF")
input.on_button_pressed(Button.A, on_button_pressed_a)
```

3. Point your breadboard at your **partner's** receiver (close: it's not as bright as a real remote), and press **A**. Their micro:bit does whatever that button does on their remote. Your micro:bit **is** a remote now!
4. Check with the phone camera: does your infrared LED flash when you press **A**?

Inside each flash, the infrared LED flickers 38,000 times a second. The receiver only listens for that flicker, so sunlight and lamps don't set it off.

### Then: record and replay
Why type the codes in? Let the micro:bit **record** whatever it hears, and **replay** it on **B**:

```python
heard = ""

def on_ir_datagram():
    global heard
    heard = makerbit.ir_datagram()
    OLED.clear()
    OLED.write_string_new_line("Heard: " + heard)
makerbit.on_ir_datagram(on_ir_datagram)

def on_button_pressed_b():
    makerbit.send_ir_datagram(heard)
    OLED.write_string_new_line("Sent it again!")
input.on_button_pressed(Button.B, on_button_pressed_b)
```

Press a button on your remote, then point your breadboard at your partner's receiver and press **B**. It's a copy of the remote, and you never had to know what the code was. This is a **replay attack**.

### Why is this hacking?
- **A remote has no secret.** Anything that sends the same flashes **is** the remote, as far as the TV knows. Nobody minds for a TV: you have to be in the room, and the worst you can do is change the channel.
- **But a door is different.** Some early car key fobs used infrared, and crooks recorded them and played them back, just like you did. In Week 5 you'll see the same attack by radio, which goes through walls, and how real car keys beat it.
- **Infrared is everywhere:** remotes, air conditioning, the beams across lift doors and in shop doorways, hand dryers and taps that see your hands, night-vision cameras, and the face scanner on some phones (it shines dots of infrared you can't see).

![Record: the remote sends its code, 0x00FF30CF, and your micro:bit's receiver remembers it. Replay: your micro:bit's infrared LED sends the same code to your partner's micro:bit, which can't tell the copy from the real remote.](ideas/record_replay.png)

### Change it
- Make different buttons play different notes, so the remote's a piano.
- Count how many times each button's been pressed, and show it on the screen.
- Make **A** and **B** send two different codes.
- Show the button number in big numbers with `OLED.write_num(button)`.

### Challenges: more remote hacking
They get harder as you go down.
1. **Remote-controlled lights:** wire up Week 1's red, amber and green LEDs (pin 0's taken: use 1, 2 and 12), and make buttons 1, 2 and 3 switch them on and off.
2. **A remote-controlled Etch-a-Sketch:** Week 2's Etch-a-Sketch, but the remote's arrow buttons move the pen.
3. **A secret button code:** the micro:bit shows a happy face only after the remote's buttons are pressed in the right order, like 4, 2, 7. (Next week you'll build safes properly.)
4. **A learning remote:** press **A** to record up to three codes into a list, then the micro:bit's buttons play them back: **A** the first, **B** the second, and the logo the third.
5. **One press, lots of codes:** a "macro" that sends several codes in a row, with a short pause between, like "TV on, channel 4, volume up". (Hint: a list of codes and a `for` loop.)
6. **An infrared tripwire,** like a bank in a film (with another pair): your LED sends a code every tenth of a second across a gap to their receiver. If their receiver hears nothing for half a second, something's broken the beam: sound the alarm. (Hint: remember `input.running_time()` when each code arrives.)
7. **Infrared chat:** send numbers to your partner's micro:bit by infrared, not radio. (Hint: the transmitter extension can make a code from two numbers: type `makerbit.` and look.) Which is better for secrets, infrared or radio? Why?

### More to try
Still going? Pick any of these: they're not in order.
- **What blocks infrared?** Put things between the remote and the receiver: paper, your hand, a glass, a plastic bag, a water bottle. Which let it through?
- **Bank shot:** can you bounce the remote's flashes off the ceiling, or a wall, or a whiteboard, and still reach the receiver?
- **How far, and what angle?** How far away does the remote still work? From the side? Behind the receiver?
- **Remotes from home:** do other remotes show codes? Many don't, because they speak a different code "language" (a **protocol**): the receiver only understands one, called **NEC**.
- **Remote-control music:** each button on the remote plays a different note on the micro:bit's speaker. Can you play a tune?
- **Count the flashes:** each press of a button is 32 flashes, 0 or 1, one after the other. Write your code in binary (each hex digit is four 0s and 1s): can you see a pattern between the buttons?
- **Sunlight:** does the receiver work by a sunny window? Sunlight is full of infrared.

### Download it to your micro:bit
1. Plug the USB cable into the micro:bit, in its slot on the breakout board.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is running on the real micro:bit, and your circuit!
4. Changed your code? Download it again.

### Before you go
- Unplug the USB cable, then put every part back in the kit box (the remote too!), so it's all there next week. Keep your paper with the remote's codes in the box.
- **Show your family** at pickup: tell them how a remote really works, and what a replay attack is.
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, or copy the **link** onto paper. It opens in MakeCode at home, no account needed. More: [Keeping your projects](../saving.md).

---

[← Week 2](week_2.md) · [All weeks](students.md) · [Week 4 →](week_4.md)
