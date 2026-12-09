# Traffic Lights
> **Not in the Blocks course any more.** Week 6 now does [light strips on crocodile clips](week_6_kit.md), which costs far less. This guide is kept for the planned [micro:bit Inventors](../../Other%20Courses/IDEAS.md#microbit-inventors-a-whole-course-on-the-breadboard) course, which would use breadboards every week.

MakeCode: https://makecode.microbit.org/

## Getting started: connecting the micro:bit to other things
So far everything has happened on the micro:bit itself: its screen, buttons, speaker and sensors. But a micro:bit can also control **other things**: lights, buzzers, motors, even robots. Today you'll wire up your own traffic lights.

**The pins.** Look at the gold strip along the bottom of your micro:bit. The big holes are pins **0**, **1**, **2**, **3V** and **GND**, and between them are lots of tiny pins too. Your code can switch a pin **on** (1) or **off** (0), and whatever is wired to that pin switches on and off with it. That's how every gadget, robot and set of real traffic lights works.

**The breakout.** The tiny pins are much too small to put wires on. A **breakout board** has a slot that the micro:bit plugs into, and it "breaks out" every pin onto a row of metal pins that wires push onto, each labelled with its number. On ours, GND is labelled **0V**.

**The breadboard.** A board full of holes for building circuits. You push LEDs, resistors and wires into the holes, and pull them out again when you've finished: no glue, no soldering. Hidden metal strips inside join some of the holes together:
- Every **numbered line of five holes** is joined: f to j in the top half, a to e in the bottom half. Two legs in the same line are connected.
- The **gap** in the middle splits the top half from the bottom half.
- The long **+** and **−** lines along the edges are joined all the way along. We use the **−** line for GND.
- Every hole has a name: its letter and its number, like **h3**.

![Inside a breadboard: each numbered line of five holes is joined, the gap splits the two halves, and the + and − lines along the edges are joined all the way along.](diagrams/breadboard_inside.png)

**Jumper wires** join the breakout's pins to holes in the breadboard.

**A circuit is a loop.** Electricity flows out of a pin, through your LED, and back to **GND**. If there's a gap anywhere in the loop, nothing lights. That's why every LED needs two wires: one from a pin, and one back to GND.

Work in pairs. Find the **Pins** blocks in MakeCode under **Advanced → Pins**.

## LED tips (read this first!)
- An LED only works **one way round**. The **long leg** goes towards the micro:bit pin. The **short leg** goes towards **GND** (called **0V** on the breakout board).
- The **resistor** stops too much electricity going through the LED. It doesn't matter which way round the resistor goes.
- If an LED doesn't light, flip it round before you change anything else!

## Step 1: Blink one LED
You need: the Kitronik prototyping board (a breakout board and a breadboard on one base), a red LED, a resistor, 2 short jumper wires.

![Wiring diagram: the micro:bit plugged into the Kitronik breakout. A jumper wire from pin 0 to j3, next to the red LED's long leg in h3, and one from 0V to the minus line. A resistor goes from i4, the LED's short leg's line, up to the minus line.](diagrams/traffic_1_one_led.png)

Plug your micro:bit into the breakout's slot, with its screen facing you. Now every pin is on the breakout's row of pins, labelled **0**, **1**, **2**... (GND is called **0V** there).

Remember: each numbered line of five holes is joined, and holes have names like **h3** (see [Getting started](#getting-started-connecting-the-microbit-to-other-things)).

1. Push the **red** LED into **h3** and **h4**, long leg on the left (in h3).
2. Put a resistor from **i4** up to the **blue − line** at the top.
3. Jumper wires from the breakout to the breadboard: pin **0** → **j3**, and **0V** → the **− line**.
4. Make this code:
   - **forever** → **digital write pin P0 to 1** → **pause 500 ms** → **digital write pin P0 to 0** → **pause 500 ms**
5. Download it. Blinking? You just controlled the real world with code!

**Change it:** make it blink faster. Make it flash like a lighthouse (short flash, long gap). Make it only light when you press A.

## Step 2: Three LEDs on the breadboard
Keep your red LED from Step 1, and add amber and green. You need: amber and green LEDs, 2 more resistors, 2 more jumper wires.

![Wiring diagram: the micro:bit plugged into the Kitronik breakout. Jumper wires from pins 0, 1 and 2 to the red, amber and green LEDs' long legs, and from 0V to the minus line. Each LED's short leg has a resistor up to the minus line.](diagrams/traffic_2_breadboard.png)

1. Push the new LEDs into row **h**, long leg on the left: **amber** in h10 and h11, **green** in h16 and h17.
2. Put a resistor from each new LED's short leg line up to the **blue − line**: from **i11** and **i17**.
3. Jumper wires from the breakout to the breadboard:
   - pin **0** → **j3** (red, already there)
   - pin **1** → **j10** (amber)
   - pin **2** → **j16** (green)
   - **0V** → the **− line** (already there)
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
  - If your red LED flickers when sound plays, it's because the micro:bit also sends sound out of pin 0. Move the red LED's jumper wire to another pin, like **8**, or add **set audio pin enabled false** in **on start**.
- **More pins:** the breakout has lots more pins than 0, 1 and 2. Move your lights to pins 8, 12 and 16 (change the code to match). Can you add a fourth light, or a second set?
- **Radio traffic lights:** one micro:bit is the control room. When it sends a message, another pair's lights change. (Remember your radio group number from Week 5!)
- **Crossroads:** two sets of lights that take turns, so they're never both green. Can you make it safe?
