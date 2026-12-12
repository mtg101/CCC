# micro:bit Inventors
## Week 2: Pedestrian Crossing
Week 2 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb3-2](https://mtg101.github.io/CCC/mb3-2)** ([TV version](https://mtg101.github.io/CCC/mb3-2/tv))

How every class works, breadboard tips, and how to ask for help: [the course page](students.md).

Last week: one LED and a button. Today: real UK traffic lights, then a crossing with a button and a beeping green man.

### Quick win: three LEDs
Keep your red LED from last week (take the button out for now, or leave it: it won't get in the way). Add amber and green.

![Wiring diagram: the micro:bit plugged into the Kitronik breakout. Jumper wires from pins 0, 1 and 2 to the red, amber and green LEDs' long legs, and from 0V to the minus line. Each LED's short leg has a resistor up to the minus line.](diagrams/traffic_lights.png)

1. Push the LEDs into row **h**, long leg on the left: **red** in h3 and h4, **amber** in h10 and h11, **green** in h16 and h17.
2. A resistor from each short leg's line up to the **− line**: from **i4**, **i11** and **i17**.
3. Jumper wires: pin **0** → **j3**, pin **1** → **j10**, pin **2** → **j16**, and **0V** → the **− line**.
4. Test each LED: **digital write pin P0 to 1**, then P1, then P2.

### Main build: the real traffic light sequence
UK traffic lights go: **red** → **red and amber** → **green** → **amber** → back to red.

Build it in a **forever** loop. Each stage: set all three pins (1 = on, 0 = off), then **pause**.

| Stage | P0 red | P1 amber | P2 green | pause |
|---|---|---|---|---|
| Stop | 1 | 0 | 0 | 3000 ms |
| Get ready | 1 | 1 | 0 | 1000 ms |
| Go | 0 | 0 | 1 | 3000 ms |
| Stopping | 0 | 1 | 0 | 1000 ms |

Check the pattern in the simulator first: it shows which pins are on.

### Then: a pedestrian crossing
Put your button back (or add it now): across the middle gap in **e20**, **f20**, **e22** and **f22**.

![Wiring diagram: the three traffic light LEDs as before, plus a button across the middle gap in e20, f20, e22 and f22. A jumper wire from pin 8 to j20, a short wire from j22 to the minus line, and 0V to the minus line.](diagrams/crossing.png)

1. Jumper wires: pin **8** → **j20**, and a short one from **j22** to the **− line**.
2. Change your code so the lights stay **green** until someone presses the button. Then: **amber**, then **red**. While it's red, show a walking person on the micro:bit's screen and **beep**: it's safe to cross! Then **red and amber**, and back to green.
3. Remember **set pull pin P8 to up** in **on start**, and that a press reads **0**.

**Red LED flickering when it beeps?** The micro:bit also sends sound out of pin 0. Add **set audio pin enabled false** (under **Music**) to **on start**, so the sound only comes from the speaker.

### Change it
- Make the green light last longer.
- Make the beeps faster as the crossing time runs out.
- Show a countdown on the screen while it's safe to cross.

### Challenge
- Do traffic lights in other countries use the same order? Make another country's.
- **Radio traffic lights:** another pair's micro:bit is the control room. When it sends a message, your lights change. (Remember radio groups!)
- **Crossroads:** two sets of lights that take turns, so they're never both green. Can you make it safe?

### Download it to your micro:bit
Try your code in the simulator first, then:
1. Plug the USB cable into the micro:bit, in its slot on the breakout board.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is running on the real micro:bit, and your circuit!
4. Changed your code? Download it again.

---

[← Week 1](week_1.md) · [All weeks](students.md) · [Week 3 →](week_3.md)
