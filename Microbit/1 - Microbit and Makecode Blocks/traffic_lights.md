# Week 6: Traffic Lights
Back to the [student page](students.md) · MakeCode: https://makecode.microbit.org/

The micro:bit has big gold **pins** along the bottom: **0**, **1**, **2**, **3V** and **GND**. Code can switch a pin **on** (1) or **off** (0). Connect an LED to a pin, and your code switches the LED on and off. That's how every gadget, robot and set of real traffic lights works.

Work in pairs. Find the **Pins** blocks in MakeCode under **Advanced → Pins**.

## No kit today? Traffic lights without wires
No breadboards, LEDs or crocodile clips? You can still build traffic lights, using just your micro:bit.

**The screen is the traffic light.** The lights on the screen are all the same colour, so use *where* they are, like a real traffic light: **top row = red**, **middle row = amber**, **bottom row = green**.

1. **Quick win:** use **show leds** to light up just the top row. That's red!
2. **The real sequence:** in a **forever** loop, show each stage with **show leds**, then **pause**. Same order and timings as the table in Step 3 below (red, red + amber, green, amber).
3. **Pins without wires:** the gold pins can also be *inputs*. Find **on pin P0 pressed** under **Input**. Hold **GND** with one hand and touch **P0** with the other: your body completes the circuit. Use it as a "car waiting" sensor: when a car is waiting, the lights change to green.

**Change it:** make the green light last longer. Add a beep when the lights change.

**Challenges:** the pedestrian crossing and radio traffic lights in Step 4 work without any kit too: just use the screen instead of LEDs.

## LED tips (read this first!)
- An LED only works **one way round**. The **long leg** goes towards the micro:bit pin. The **short leg** goes towards **GND**.
- The **resistor** stops too much electricity going through the LED. It doesn't matter which way round the resistor goes.
- If an LED doesn't light, flip it round before you change anything else!

## Step 1: Blink one LED (crocodile clips)
You need: 1 LED with a resistor on its short leg, 2 crocodile clip leads.

1. Clip one lead from pin **0** to the LED's **long leg**.
2. Clip the other lead from **GND** to the end of the **resistor**.
3. Make this code:
   - **forever** → **digital write pin P0 to 1** → **pause 500 ms** → **digital write pin P0 to 0** → **pause 500 ms**
4. Download it. Blinking? You just controlled the real world with code!

**Change it:** make it blink faster. Make it flash like a lighthouse (short flash, long gap). Make it only light when you press A.

## Step 2: Three LEDs on a breadboard
You need: a breadboard, red, yellow and green LEDs, 3 resistors, 4 crocodile-to-pin leads (crocodile clip one end, pin the other).

A breadboard has hidden metal strips inside. Every hole in the same short row (a-e, or f-j) is connected. The long lines down the sides (marked + and −) are connected all the way along.

1. Push each LED into the breadboard so its two legs are in **different** rows. Long leg on the left, short leg on the right.
2. Put a resistor from each LED's **short leg row** to the **− line** down the side.
3. Clip the leads onto the micro:bit:
   - pin **0** → row with the **red** long leg
   - pin **1** → row with the **yellow** long leg
   - pin **2** → row with the **green** long leg
   - **GND** → the **− line**
4. Test each LED by changing your Step 1 code to use P0, then P1, then P2.

## Step 3: The real traffic light sequence
UK traffic lights go: **red** → **red + amber** → **green** → **amber** → back to red.

Build it in a **forever** loop. Each stage is: set all three pins (1 = on, 0 = off), then **pause**.

| Stage | P0 red | P1 amber | P2 green | pause |
|---|---|---|---|---|
| Stop | 1 | 0 | 0 | 3000 ms |
| Get ready | 1 | 1 | 0 | 1000 ms |
| Go | 0 | 0 | 1 | 3000 ms |
| Stopping | 0 | 1 | 0 | 1000 ms |

Try it in the simulator first: it shows which pins are switched on, so you can check the pattern before you download.

**Change it:** make the green light last longer. Show a ✓ or ✗ on the micro:bit screen to match the lights. Do traffic lights in other countries use the same sequence?

## Step 4: Stretch challenges
- **Pedestrian crossing:** the light stays green until someone presses **A**. Then it goes amber, then red, the screen shows a walking person, and the speaker beeps while it's safe to cross.
  - If your red LED flickers when sound plays, it's because the micro:bit also sends sound out of pin 0. Move the red LED to another pin with a breakout board, or add **set audio pin enabled false** in **on start** (micro:bit V2).
- **Breakout board:** plug the micro:bit into an edge-connector breakout on the breadboard. Now you can use lots more pins (try 8, 12 and 16) and no crocodile clips.
- **Radio traffic lights:** one micro:bit is the control room. When it sends a message, another pair's lights change. (Remember your radio group number from Week 5!)
- **Crossroads:** two sets of lights that take turns, so they're never both green. Can you make it safe?
