# micro:bits: Python Hackers
## Week 6: Red Team, Blue Team
Week 6 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-hack-6](https://mtg101.github.io/CCC/mb-hack-6)** ([TV version](https://mtg101.github.io/CCC/mb-hack-6/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

**Asking for help?** Say what you're trying to do and what happens instead, like "our vault's alarm works on its own, but nothing goes in the log when it goes off", not just "it's broken".

Companies pay people to break into their own buildings and computers, to find the holes before the crooks do. The defenders are the **blue team**, and the attackers are the **red team**. Today your pair builds a **vault** to guard a secret, with everything you've learned. There are no steps to follow: you plan it and build it. Then pick how you want to test it.

### Pick how you want to play
- **Red team, blue team:** you swap with another pair and try to break into each other's vaults. Every way in you find, you write up as a **vulnerability report**, so they can fix it.
- **Master locksmith:** design your own lock, any kind you like, even one nobody's built before. Then **you're your own red team**: you attack it yourselves, write up the holes, and fix them. Nobody else attacks it (unless you ask them to).

Both are real jobs: companies pay red teams to attack them, and locksmiths and security engineers to build things that are hard to break. Not sure? Start as a locksmith: you can always ask for a red team later.

At pickup, your families get to try.

### The rules (read these first)
Real red teams have written permission, and rules about what they're allowed to do. So do you:
- **Only the vault you've been given,** in this room, today.
- **Allowed:** pressing its buttons, swiping any card from your kit, sending radio messages in its group, moving a magnet or your hand near its sensors, watching and listening, and asking its owners questions (they don't have to answer truthfully!).
- **Not allowed:** touching its wires or breadboard, unplugging anything, looking at its laptop or its code, or breaking anything. If you think you'd need to, write it in your report instead.
- **Stop** when the owners or an assistant say stop.

In the UK, breaking into a computer without permission is against the law, even if you don't change anything (the **Computer Misuse Act**). With permission, it's a job.

### 1. Plan your vault (10 minutes)
Your vault guards a **secret**: a word that shows on the screen only when someone gets in properly. Pick a way in, and at least one defence, from what you've built (or invent your own):

| Way in | Defences you could add |
|---|---|
| A code on buttons (Week 4's safe, or the controller as a keypad) | Lock out after 3 wrong tries; don't show the code as it's typed; a longer code |
| A swipe card (Week 4's door) | Two-factor: card **and** a PIN; three strikes; log every swipe |
| A radio key fob (Week 5's door) | A rolling code; lock out the spy; only open for a strong signal; scramble its messages |
| An infrared remote (Week 3): one button's code opens it | A code of several buttons in a row; lock out wrong codes (but anyone who records it can replay it: can you fix that?) |
| A combination dial: the knob (Week 1), like a real safe (the code's below) | Don't beep when a number's right; more numbers; a lockout |
| A secret knock: the micro:bit's microphone (`input.sound_level()`) hears a pattern of knocks | Check the gaps between knocks too, not just how many |
| A secret move: tilt the micro:bit in a pattern (`input.on_gesture`, like logo up, then shake) | A longer pattern; a lockout |
| Any of these, plus an alarm (Week 4) | The reed switch on the vault's lid, or the PIR watching it, sets off a siren |

**Every vault keeps a log** (Week 4's `add_to_log`): every try, right or wrong, with the time. A real blue team watches its logs, so it knows how it was attacked.

**A combination dial, to start from:** the knob on pin 1 ([its wiring](diagrams/knob.png): you don't need the LED) picks a number from 0 to 9, shown on the micro:bit. Turn to each number of the code and press **A**. **B** shuts it again.

```python
combo = [3, 7, 2]
step = 0
opened = False

def dial():
    return pins.analog_read_pin(AnalogPin.P1) * 10 // 1024

def on_button_pressed_a():
    global step, opened
    if dial() == combo[step]:
        step = step + 1
        music.play_tone(880, 100)
        if step == len(combo):
            opened = True
            music.play_tone(1047, 500)
    else:
        step = 0
        music.play_tone(131, 300)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global step, opened
    opened = False
    step = 0
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_forever():
    if opened:
        basic.show_icon(IconNames.YES)
    else:
        basic.show_number(dial())
basic.forever(on_forever)
```

It has a hole on purpose: can you spot it? (Listen to it.)

Write down together:
1. **What it does**, in one sentence.
2. **Which parts**, and **which pins** (see the table below: two parts can't use the same pin).
3. **Your test table:** one row for each thing it should do, and each thing it should stop. "Wrong code three times → locked for 30 seconds, and the log says so."

Show your plan to an assistant.

### 2. Build it one part at a time
Don't build everything and then hope! Add **one part**, write the code just for that part, and test it. When it works, add the next. One of you builds, the other types, then swap for the next part.

**Make each part its own function**, like `who()` and `add_to_log()`. Then the main code reads like your plan. When it's done, run your test table, every row.

### 3. Break in (15 minutes)
**Red team, blue team:** an assistant swaps you with another pair. Look at their vault (don't touch the wires!). **Master locksmiths:** attack your own lock. Either way, think like an attacker:
- **Guessing:** how many codes are there? Is there a lockout? Does it tell you anything as you go, like the leaky safe?
- **Watching:** can you see the code being typed? Does it make a different sound for right and wrong?
- **Radio:** can you hear its messages, and replay them? What group is it in? (Week 5's spy.)
- **Sensors:** can you get past the alarm slowly, or from the side? Fool the reed switch with a magnet of your own?
- **People:** will the owners tell you something useful if you ask nicely? Real attackers try this first. (This is how phishing works.)

Every way in you find (or nearly find) goes on a **vulnerability report**, one for each hole:

| | |
|---|---|
| **Vault** | Whose vault, and what it is |
| **What's wrong** | One sentence: "The safe has no lockout" |
| **How we did it** | The steps, so the owners can do it too: "We tried all 16 codes. It took 3 minutes." |
| **How bad** | Low, medium or high: could anyone do it, and what would they get? |
| **How to fix it** | Your idea: "Lock it for 30 seconds after 3 wrong codes" |

Give your reports to the vault's owners (locksmiths: keep your own), and an assistant writes each hole on the board with a number: **CCC-2026-001**, **CCC-2026-002**…

### 4. Fix it (10 minutes)
Read the reports about your vault. Fix the worst hole first. Then try it again (or ask the red team to): did your fix work? (Testing the fix is part of the job.) Check your log too: does it show their attack?

### Real security works like this
- **CVEs:** when someone finds a hole in real software, it gets a number on a public list, like `CVE-2014-0160` (a famous one, nicknamed Heartbleed, in the padlock part of websites). Your numbers on the board work the same way. There are hundreds of thousands of CVEs: every program has bugs.
- **Responsible disclosure:** if you find a hole in something real, you don't tell the world, and you don't use it. You tell the owners privately, and give them time to fix it. Many companies pay a **bug bounty** for this: some have paid people thousands of pounds for one report.
- **Always with permission:** red teams and **penetration testers** have it in writing, with rules about what they can and can't touch, just like yours today. Without it, it's a crime.
- **It's a job:** penetration testers, security analysts (who read logs all day, looking for attackers), and the people who build safer locks, cards and apps. The UK government runs free courses and competitions for teenagers who like this: [CyberFirst](https://www.ncsc.gov.uk/cyberfirst).

### The parts, and their pins
| Part | Pins | Wiring diagram | Extension |
|---|---|---|---|
| LEDs (traffic lights) | 0, 1, 2 | [Week 1](diagrams/traffic_lights.png) | none |
| A button | 8 | [Week 1](diagrams/crossing.png) | none |
| Knob | 1 | [Week 1](diagrams/rgb_knob.png) | none |
| RGB LED | 13, 14, 15 | [Week 1](diagrams/rgb_knob.png) | none |
| Screen | 19 and 20 | [Week 2](diagrams/oled.png) (or from the + and − lines: [Week 3](diagrams/ir_oled.png)) | **SSD1306_OLED** |
| Controller (4 buttons) | 13, 14, 15, 16 | [Week 2](diagrams/controller.png) | none |
| Distance sensor | 1 (TRIG) and 2 (ECHO) | [Week 4's tripwire](diagrams/distance_oled.png) | **sonar** |
| PIR (motion) | 8 | [Week 4](diagrams/door_alarm.png) (without the card reader: [this one](diagrams/alarm_oled.png); on its own: [this one](diagrams/pir_oled.png)) | none |
| Reed switch (door) | 12 | [Week 4](diagrams/door_alarm.png) (without the card reader: [this one](diagrams/alarm_oled.png); on its own: [this one](diagrams/reed_oled.png)) | none |
| Card reader | 13, 14, 15, 16 | [Week 4](diagrams/rfid_oled.png) | **MFRC522** |
| Infrared receiver | 8 | [Week 3](diagrams/ir_oled.png) | **makerbit-ir-receiver** |
| Infrared LED | 0 (must be 0, 1 or 2) | [Week 3](diagrams/ir_oled.png) | **makerbit-ir-transmitter** |
| Light strip (a flashing alarm light) | 0 | [this diagram](diagrams/strip_distance.png) | **neopixel** |

**Two parts on the same pin?** Move one:
- The **card reader** can't move: its extension always uses pins 13 to 16. Move the other part. (So the card reader and the controller can't both be in one vault: pick one, or use **A** and **B** for a PIN.)
- The **knob** has to stay on pin **0, 1 or 2**: of the free pins, only those can read a number from 0 to 1023. Keep the **infrared LED** on 0, 1 or 2 as well.
- The **infrared receiver**, the **PIR** and Week 1's **crossing button** all use pin 8 in their weeks: move one.
- Everything else can go on any free pin from **0, 1, 2, 8, 12, 13, 14, 15** and **16**: wire it there, and change the pin in your code to match. (The other pins are busy with the micro:bit's own lights and buttons.)
- **Power:** lots of parts need 3V and 0V. Join 3V to the **+ line** and 0V to the **− line** once, then take power from the lines, like Week 3 onwards.
- **The light strip** runs from the micro:bit's 3V: keep its brightness at 40 or less.

### When it doesn't work
It won't, at first: that's normal, even for professionals. Don't guess. Use what you've learned:
- **Circuit or code?** (Week 1.) Does the part work with a tiny program that only tests that part? Then it's your code.
- **Make it tell you.** `serial.write_line` and **Show data**, or show a number on the screen. Your log helps here too.
- **Go back a step.** It worked before you added the last part? The bug is in the last part. That's why you build one part at a time.
- **Explain it to your partner,** line by line. Halfway through, you'll often spot it yourselves.

### Finished early?
- **Add another layer:** real banks have a door, then a safe, then an alarm. If one's beaten, the next still stands. Security people call it **defence in depth**.
- **A security desk:** your vault sends its log by radio to another micro:bit, so an attacker can't wipe the evidence (the radio group's another secret to keep).
- **Make it easy for the owner:** would your family know how to open it, with the right code or card, without you telling them? Add words on the screen.
- **Tidy the code:** are there bits you've copied and pasted? Make them a function. Do your names say what things are (`wrong_tries`, not `w`)?

### You worked like real white-hat hackers
Look at what you did today: you designed something to keep a secret safe, tested it, attacked it (or let other people attack it, and listened to what they found without getting cross), and fixed it. And as attackers, you followed the rules, wrote down exactly what you did, and helped fix it rather than showing off. That's how the people who look after banks, hospitals, phones and power stations work. The only difference is the size.

### At pickup
Leave your vault running, and challenge your family to break in. Can they get the secret? Tell them how you'd stop them. Then everything goes back in the kit box.

### Download it to your micro:bit
1. Plug the USB cable into the micro:bit, in its slot on the breakout board.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is running on the real micro:bit, and your circuit!
4. Changed your code? Download it again.

### Before you go
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, or copy the **link** onto paper. It opens in MakeCode at home, no account needed. More: [Keeping your projects](../saving.md).

---

[← Week 5](week_5.md) · [All weeks](students.md)
