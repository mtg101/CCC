# micro:bit Inventors
## Week 4: How Far Away?
Week 4 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb3-4](https://mtg101.github.io/CCC/mb3-4)** ([TV version](https://mtg101.github.io/CCC/mb3-4/tv))

How every class works, breadboard tips, and how to ask for help: [the course page](students.md).

The micro:bit can feel light, heat, tilt and sound, but it can't tell how far away things are. Today you give it a new sense: a **distance sensor**. It works like a bat: it sends out a sound too high for us to hear, and times how long the echo takes to come back.

### Quick win: how far is your hand?
![Wiring diagram: the red LED on pin 0 as before. A distance sensor standing in f20 to f23 (VCC, TRIG, ECHO, GND), facing out. 3V to j20, pin 1 to j21, pin 2 to j22, and a short wire from j23 to the minus line.](diagrams/distance.png)

1. Keep your red LED on pin 0. Push the sensor's four pins into **f20** to **f23**, standing up and facing out, away from the micro:bit.
2. **Read the labels on its pins.** The order here is VCC, TRIG, ECHO, GND. If yours is different, follow the labels.
3. Jumper wires: **3V** → **j20** (VCC), pin **1** → **j21** (TRIG), pin **2** → **j22** (ECHO), and a short one from **j23** (GND) to the **− line**.
4. In MakeCode, click **Extensions**, search **sonar**, and add it.
5. Build:
   - **forever** → **show number (sonar ping trig P1 echo P2 unit cm)** → **pause 200 ms**
6. Download it, and move your hand towards the sensor and away. The number is how far away your hand is, in centimetres!

**The simulator can't see your hand:** this week, the real sensor is the test.

### Main build: a parking sensor
Cars have these: they beep faster as you get closer to the wall.
1. Make a variable **distance**, and set it to the **sonar ping** reading in **forever**.
2. **If distance < 10:** turn the LED on and play a beep, quickly, again and again: you're about to crash!
3. **Else if distance < 30:** a beep with a longer pause: getting close.
4. **Else:** LED off, no beeps.

### Then: an intruder alarm
Point the sensor across a doorway, or the gap between two books. When something comes closer than usual, sound the alarm and flash the LED.

Press **A** to **arm** it, and **B** to switch it off.

### Change it
- Show a picture instead of a number: a smile when you're far away, a frown when you're close.
- Make the LED's brightness follow the distance (**analog write**, from Week 3).
- Measure things round the room: how tall is the table? How far is the wall?

### Challenge
- A **theremin** you don't touch: the distance sets the note. Wave your hand to play a tune!
- Put the traffic lights back from Week 2: green when it's far, amber when it's close, red when it's too close.
- **Radio doorbell:** when someone comes near your sensor, send a radio message to another table's micro:bit.

### Download it to your micro:bit
Try your code in the simulator first, then:
1. Plug the USB cable into the micro:bit, in its slot on the breakout board.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is running on the real micro:bit, and your circuit!
4. Changed your code? Download it again.

---

[← Week 3](week_3.md) · [All weeks](students.md) · [Week 5 →](week_5.md)
