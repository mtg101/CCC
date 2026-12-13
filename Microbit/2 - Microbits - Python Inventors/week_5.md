# micro:bits: Python Inventors
## Week 5: Alarm!
Week 5 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-inv-5](https://mtg101.github.io/CCC/mb-inv-5)** ([TV version](https://mtg101.github.io/CCC/mb-inv-5/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

Today you build a real alarm: the distance sensor is a tripwire, a light strip flashes and the micro:bit wails, and only your secret code turns it off. Real alarms, game consoles and washing machines are all built the same way: the program is always in one **mode**, and things that happen switch it to another.

### Quick win: lights that see you coming
![Wiring diagram: the distance sensor in f20 to f23 as in Week 3, and a short light strip below the breadboard. Pin 0 to j5, a short wire from f5 to e5 across the gap, and the yellow (data) pin of the strip's cable in a5. 3V to j20, and a short wire from i20 to the top plus line. Long wires at the left join the top plus and minus lines to the bottom ones. The strip's 5V wire goes in the bottom plus line, its GND wire in the bottom minus line. Pin 1 to j21, pin 2 to j22, and j23 to the top minus line.](diagrams/strip_distance.png)

1. **Build:** the distance sensor from Week 3, in **f20** to **f23** (pin **1** → **j21**, pin **2** → **j22**, **j23** → the top **− line**), but this time **3V** → **j20** *and* a short wire from **i20** to the top **+ line**, so the strip can share the power.
2. **The strip:** push the pins of its cable into the breadboard: **yellow** (data) into **a5**, **red** into the bottom **+ line**, **black** into the bottom **− line**. The **white** one isn't used: leave it out. Then pin **0** → **j5**, a short wire across the gap from **f5** to **e5**, and two long wires at the left-hand end joining the top **+** and **−** lines to the bottom ones. **0V** → the top **− line**.
3. **Code:** add two extensions: **sonar** and **neopixel**. Then:

```python
strip = neopixel.create(DigitalPin.P0, 8, NeoPixelMode.RGB)
strip.set_brightness(40)

def on_forever():
    distance = sonar.ping(DigitalPin.P1, DigitalPin.P2, PingUnit.CENTIMETERS)
    if 0 < distance < 20:
        strip.show_color(neopixel.colors(NeoPixelColors.RED))
    else:
        strip.show_color(neopixel.colors(NeoPixelColors.GREEN))
    basic.pause(100)
basic.forever(on_forever)
```

4. Download it, and walk your hand towards the sensor. Why `0 < distance`? The sensor says **0** when it hears no echo at all, and 0 isn't "very close"!

### Then: a distance meter
The closer you get, the more lights come on:

```python
def on_forever():
    distance = sonar.ping(DigitalPin.P1, DigitalPin.P2, PingUnit.CENTIMETERS)
    lit = 8 - distance // 5
    strip.clear()
    for i in range(lit):
        strip.set_pixel_color(i, neopixel.colors(NeoPixelColors.BLUE))
    strip.show()
    basic.pause(100)
basic.forever(on_forever)
```

What happens when `distance` is 60, so `lit` is less than 0? Try it. Why does `range` not mind?

### Then: the alarm
The program is always in one of three **modes**: `"off"`, `"armed"` or `"alarm"`. Touch the logo to arm it, and you have 3 seconds to get out of the way.

```python
pins.set_audio_pin_enabled(False)
strip = neopixel.create(DigitalPin.P0, 8, NeoPixelMode.RGB)
strip.set_brightness(40)
mode = "off"

def on_logo_pressed():
    global mode
    if mode == "off":
        for i in range(3, 0, -1):
            basic.show_number(i)
        basic.clear_screen()
        mode = "armed"
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)

def on_forever():
    global mode
    if mode == "off":
        strip.show_color(neopixel.colors(NeoPixelColors.GREEN))
    elif mode == "armed":
        strip.clear()
        strip.show()
        distance = sonar.ping(DigitalPin.P1, DigitalPin.P2, PingUnit.CENTIMETERS)
        if 0 < distance < 30:
            mode = "alarm"
    elif mode == "alarm":
        strip.show_color(neopixel.colors(NeoPixelColors.RED))
        music.play_tone(880, 200)
        strip.clear()
        strip.show()
        music.play_tone(660, 200)
basic.forever(on_forever)
```

- `global mode` tells Python "I mean the `mode` out at the top, not a new one just for this function".
- `set_audio_pin_enabled(False)` keeps the siren on the speaker, so it doesn't mess up the strip on pin 0.

### Then: the secret code
Right now nothing turns it off! Add a secret code, typed on buttons **A** and **B**. Your code is a **string**, like the words on Week 4's screen:

```python
secret = "ABBA"
entered = ""

def press(letter):
    global entered, mode
    if mode == "off":
        return
    entered = entered + letter
    if len(entered) == len(secret):
        if entered == secret:
            mode = "off"
            basic.show_icon(IconNames.YES)
        else:
            basic.show_icon(IconNames.NO)
        entered = ""

def on_button_pressed_a():
    press("A")
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    press("B")
input.on_button_pressed(Button.B, on_button_pressed_b)
```

`press` is one function that both buttons share: the button just says which letter it is.

### Test it, like a real alarm company
An alarm that doesn't go off is worse than no alarm. Before anyone trusts it, test **every** way it should work, and write the tests down so you can run them all again after every change. Copy this onto paper, do each one, and tick it:

| Do this | It should | ✓ |
|---|---|---|
| Switch it on | Glow green (off) | |
| Touch the logo | Count 3, 2, 1, then go dark (armed) | |
| Wave a hand at it, armed | Flash red and wail (alarm) | |
| Type the right code | Tick, and back to green | |
| Type a wrong code | Cross, and keep wailing | |
| Wave a hand at it, off | Nothing at all | |
| Type the code when it's off | Nothing at all | |

Then add a row for every new thing you make. **Changed the code? Run all the tests again,** not just the new one. That's the only way to know you haven't broken something that worked before. (Big companies have computers run thousands of tests like this every time anyone changes anything.)

**A test fails?** Make the program tell you what it's thinking: add `serial.write_value` lines, or show the mode on the micro:bit's screen (`basic.show_string(mode)`), so you can see which mode it's really in.

### Change it
- Change the secret code. Make it longer. Does the code still work, and why? (Look at `len(secret)`.)
- Make the tripwire closer or further away.
- A different siren: change the notes, or make the strip go red and blue like a police car.

### Challenges: a better alarm
They get harder as you go down. Add a row to your test table for each one!
1. **Show the code going in:** a dot on the micro:bit's screen for each letter typed, so you know how far you've got.
2. **A night alarm:** only arm when it's dark (the micro:bit's own `input.light_level()`), like a shop at night.
3. **Count the alarms:** remember how many times it's gone off. Press **A** and **B** together, when it's off, to see the number.
4. **A warning first**, like a real house alarm: when the tripwire goes, a new mode, `"warning"`, glows amber for 10 seconds while you type the code. Only then does it go to `"alarm"`.
5. **Three wrong codes** and the alarm goes off straight away, even when it's armed.
6. **Tell a friend:** when the alarm goes off, send a radio message, so a partner's micro:bit across the room shows a skull. Or a **silent alarm**: no siren at all, just the message.
7. **Change the code:** a way to set a new secret code, but only after typing the old one first.

### More to try
Still going? Pick any of these: they're not in order. Some use the micro:bit's own sensors, and some need another pair.
- **A countdown on the strip:** when you arm it, all 8 lights come on, and one goes out each second. When they're all out, it's armed.
- **A calm "armed" light:** instead of all dark, one light glows dim blue while it's armed, so you know it's working.
- **Don't pick it up:** if anyone moves the micro:bit while it's armed, that sets the alarm off too (`input.on_gesture(Gesture.SHAKE, ...)`).
- **A panic button:** your kit's button, on pin 8 like Week 1, sets the alarm off straight away, even when it's off.
- **When did it go off?** Remember the time (`input.running_time()`) each time the alarm goes off. When it's off, the micro:bit can tell you how many seconds ago it last went off.
- **Draw it first:** before you add the warning mode, draw all your modes on paper as circles, with an arrow for each thing that changes the mode. Then check every arrow is in your code. (Engineers call this a **state diagram**.)
- **Linked alarms** (with another pair): if either alarm goes off, both of them do, by radio.

### Download it to your micro:bit
Try your code in the simulator first, then:
1. Plug the USB cable into the micro:bit, in its slot on the breakout board.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is running on the real micro:bit, and your circuit!
4. Changed your code? Download it again.

### Before you go
- Unplug the USB cable, then put every part back in the kit box (count the LEDs!), so it's all there next week.
- **Show your family** at pickup: tell them what you built, and open your **Share** link at home to show them your code running in the simulator.
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, or copy the **link** onto paper. It opens in MakeCode at home, no account needed. More: [Keeping your projects](../saving.md).

---

[← Week 4](week_4.md) · [All weeks](students.md) · [Week 6 →](week_6.md)
