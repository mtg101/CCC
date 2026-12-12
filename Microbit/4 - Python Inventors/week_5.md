# Python Inventors
## Week 5: Remote Sensing
Week 5 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb4-5](https://mtg101.github.io/CCC/mb4-5)** ([TV version](https://mtg101.github.io/CCC/mb4-5/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

Weather stations, space probes and smart doorbells all do this: a sensor in one place, and the reading shows up somewhere else. Today **two pairs team up**. One pair's micro:bit measures, and sends the reading by radio to the other pair's screen.

### Get into teams
Team up with another pair: one pair is the **sensor**, the other is the **screen**. Pick a **radio group** number for your team, from 0 to 255, different from every other team's. Write it on a bit of paper in front of you.

### Quick win: send a number
Both pairs, with nothing on the breadboard yet. Change `7` to your team's number.

**Sensor pair:**
```python
radio.set_group(7)

def on_button_pressed_a():
    radio.send_number(randint(1, 100))
input.on_button_pressed(Button.A, on_button_pressed_a)
```

**Screen pair:**
```python
radio.set_group(7)

def on_received_number(receivedNumber):
    basic.show_number(receivedNumber)
radio.on_received_number(on_received_number)
```

Download both. Press **A** on the sensor's micro:bit, and the number shows on the screen pair's. The simulator can do this too: it shows two micro:bits once there's radio code.

`on_received_number` is an **event**: you don't call it. It runs by itself whenever a number arrives.

### Main build: a remote distance display
**Sensor pair:** build Week 3's distance sensor (the diagram's on the [Week 3 page](week_3.md)), and add the **sonar** extension.

```python
radio.set_group(7)

def on_forever():
    radio.send_number(sonar.ping(DigitalPin.P1, DigitalPin.P2, PingUnit.CENTIMETERS))
    basic.pause(500)
basic.forever(on_forever)
```

**Screen pair:** build Week 4's screen (the diagram's on the [Week 4 page](week_4.md)), and add the **SSD1306_OLED** extension.

```python
radio.set_group(7)
OLED.init(128, 64)

def on_received_number(receivedNumber):
    OLED.clear()
    OLED.write_string_new_line("Distance:")
    OLED.write_string_new_line(str(receivedNumber) + " cm")
radio.on_received_number(on_received_number)
```

Put the sensor at one end of the room, pointing at a door or a chair, and the screen at the other. Move something in front of the sensor. Does the screen change?

### Change it
- Send a reading every second instead. Which number did you change?
- **Screen pair:** show **"Something's there!"** when the distance is less than 30.
- **Sensor pair:** flash your own micro:bit's screen every time it sends, so you can see it working.

### Challenge
- **Words, not numbers:** `radio.send_string("Intruder!")` when something comes close, and `radio.on_received_string()` on the screen end.
- **Talk back:** the screen pair presses **A** to send a message back, and the sensor pair's micro:bit beeps. Now it goes both ways.
- **Swap jobs:** the sensor end sends its temperature or light level too. How do you tell the two numbers apart? (Hint: `radio.send_value("temp", ...)`.)

### Download it to your micro:bit
Try your code in the simulator first, then:
1. Plug the USB cable into the micro:bit, in its slot on the breakout board.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is running on the real micro:bit, and your circuit!
4. Changed your code? Download it again.

---

[← Week 4](week_4.md) · [All weeks](students.md) · [Week 6 →](week_6.md)
