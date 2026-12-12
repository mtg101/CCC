# micro:bits: Python Inventors
## Week 3: How Far, on Average?
Week 3 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-inv-3](https://mtg101.github.io/CCC/mb-inv-3)** ([TV version](https://mtg101.github.io/CCC/mb-inv-3/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

A **distance sensor** works like a bat: it sends out a sound too high for us to hear, and times how long the echo takes to come back. Today your micro:bit learns how far away things are, and you teach it to ignore the odd wrong answer.

### Quick win: how far is your hand?
![Wiring diagram: the red LED on pin 0. A distance sensor standing in f20 to f23 (VCC, TRIG, ECHO, GND), facing out. 3V to j20, pin 1 to j21, pin 2 to j22, and a short wire from j23 to the minus line.](diagrams/distance.png)

1. **Build:** take out the knob and the RGB LED, and put the red LED back on pin 0: long leg in **h3**, short leg in **h4**, a resistor from **i4** to the **− line**, pin **0** → **j3**. Push the sensor's four pins into **f20** to **f23**, standing up and facing out.
2. **Read the labels on its pins.** The order here is VCC, TRIG, ECHO, GND. If yours is different, follow the labels.
3. **3V** → **j20** (VCC), pin **1** → **j21** (TRIG), pin **2** → **j22** (ECHO), and a short wire from **j23** (GND) to the **− line**.
4. **Code:** click **Extensions**, search **sonar**, and add it. Then:

```python
def on_forever():
    distance = sonar.ping(DigitalPin.P1, DigitalPin.P2, PingUnit.CENTIMETERS)
    basic.show_number(distance)
    basic.pause(200)
basic.forever(on_forever)
```

5. Download it, and move your hand towards the sensor. The number is how far away it is, in centimetres. **The simulator can't see your hand:** download often this week.

### Main build: a parking sensor
Cars have these: they beep faster as you get closer to the wall.

```python
pins.set_audio_pin_enabled(False)

def on_forever():
    distance = sonar.ping(DigitalPin.P1, DigitalPin.P2, PingUnit.CENTIMETERS)
    if distance < 10:
        pins.digital_write_pin(DigitalPin.P0, 1)
        music.play_tone(988, 100)
    elif distance < 30:
        pins.digital_write_pin(DigitalPin.P0, 0)
        music.play_tone(988, 100)
        basic.pause(400)
    else:
        pins.digital_write_pin(DigitalPin.P0, 0)
        basic.pause(100)
basic.forever(on_forever)
```

`elif` means "else if": Python checks each one in order, and does the first that's true.

### Then: smoothing out jumpy readings
Hold your hand still. Does the number jump about? Sensors sometimes get a wrong echo. Scientists fix this by taking **several readings and averaging them**:

```python
def average_distance():
    total = 0
    for i in range(5):
        total += sonar.ping(DigitalPin.P1, DigitalPin.P2, PingUnit.CENTIMETERS)
        basic.pause(20)
    return total // 5
```

Now use `distance = average_distance()` in your parking sensor. `//` divides and throws away the remainder, so you get a whole number.

### Change it
- Change the distances: start beeping at 50 cm instead of 30.
- Make the LED's brightness follow the distance: `pins.analog_write_pin(AnalogPin.P0, ...)`. Closer should be brighter!
- Average 10 readings instead of 5. Is it steadier? Is it slower?

### Challenge
- An **intruder alarm:** press **A** to arm it. If something comes closer than usual, flash the LED and sound the alarm until you press **B**.
- A **tape measure:** press **A** to measure, and show the answer. How tall is the table? How far is the wall?
- Find the **biggest** and **smallest** of your five readings, and leave them out of the average.

### Download it to your micro:bit
Try your code in the simulator first, then:
1. Plug the USB cable into the micro:bit, in its slot on the breakout board.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is running on the real micro:bit, and your circuit!
4. Changed your code? Download it again.

### Before you go
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, or copy the **link** onto paper. It opens in MakeCode at home, no account needed. More: [Keeping your projects](../saving.md).

---

[← Week 2](week_2.md) · [All weeks](students.md) · [Week 4 →](week_4.md)
