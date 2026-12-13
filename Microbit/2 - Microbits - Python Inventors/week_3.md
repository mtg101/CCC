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

### Then: a parking sensor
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
Hold your hand still. Does the number jump about? **See it as a graph:** add `serial.write_value("distance", distance)` after the `sonar.ping` line, download, and click **Show data** (**Device**) under the simulator, with the cable in. Hold your hand still: the line should be flat, but every so often it jumps. Sensors sometimes get a wrong echo.

Scientists fix this by taking **several readings and averaging them**:

```python
def average_distance():
    total = 0
    for i in range(5):
        total += sonar.ping(DigitalPin.P1, DigitalPin.P2, PingUnit.CENTIMETERS)
        basic.pause(20)
    return total // 5
```

Now use `distance = average_distance()` in your parking sensor. `//` divides and throws away the remainder, so you get a whole number.

`return` hands the answer back to whoever asked, so `distance = average_distance()` puts the average into `distance`. Check the graph again: is the line smoother?

**Test it like a scientist:** put a book exactly 10 cm from the sensor (use a ruler), and check the number. Then 20 cm, then 50 cm. Write down what you expected and what you got. Is it right every time? When is it wrong?

### Change it
- Change the distances: start beeping at 50 cm instead of 30.
- Make the LED's brightness follow the distance: `pins.analog_write_pin(AnalogPin.P0, ...)`. Closer should be brighter!
- Average 10 readings instead of 5. Is it steadier? Is it slower?

### Challenges: more measuring
They get harder as you go down.
1. **A tape measure:** press **A** to measure, and show the answer. How tall is the table? How far is the wall?
2. **A theremin:** an instrument you play without touching it. The closer your hand, the higher the note: `music.play_tone(1000 - distance * 10, 100)`. Keep it in tune: what happens when `distance` is over 100?
3. **An intruder alarm:** press **A** to arm it. If something comes closer than usual, flash the LED and sound the alarm until you press **B**.
4. **Inches too:** press **B** to switch between centimetres and inches (1 inch is about 2.54 cm). Show `cm` or `in` first, so you know which.
5. **A people counter:** count how many times something passes in front of the sensor. Careful: a hand that stays there should only count once. (Hint: a variable that remembers whether something was there last time.)
6. **Leave out the silly ones:** find the **biggest** and **smallest** of your five readings, and leave them out of the average. (Hint: keep the readings in a list, then `max()` and `min()`.)
7. **A speed meter:** take a reading, wait half a second, take another. How far did your hand move? That's its speed. Show it in cm per second.

### More to try
Still going? Pick any of these: they're not in order. Some use the micro:bit's own sensors, and some need another pair.
- **Robot eyes:** the micro:bit shows a face that changes with distance: happy when you're far away, surprised when you get close, scared when you're very close.
- **A bar graph:** show the distance on the micro:bit's own screen, with `led.plot_bar_graph(distance, 100)`. Then the other way round, so it fills up as you get closer.
- **Wave to change:** a quick wave in front of the sensor changes the song, the picture or the LED. Make sure a hand that stays there only counts once.
- **Which things echo best?** Measure a book at 20 cm, then a jumper, a cushion, a plastic cup and your hand, all at 20 cm. Write down what the sensor says for each. Which are wrong, and why might that be? (Soft things soak up sound.)
- **Does the angle matter?** Hold the book at 20 cm, then tilt it more and more. When does the number go wrong? That's why parking sensors sometimes miss a pole.
- **How tall is the room?** Point the sensor straight up from the table. How far is the ceiling? Then from the floor. Does the difference match the table's height?
- **A door monitor** (with another pair): your sensor watches a doorway, and sends a radio message to their micro:bit each time someone walks through. They keep the count.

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

[← Week 2](week_2.md) · [All weeks](students.md) · [Week 4 →](week_4.md)
