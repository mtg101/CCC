# micro:bit Inventors
## Week 1: Your Own Buttons
Week 1 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb3-1](https://mtg101.github.io/CCC/mb3-1)** ([TV version](https://mtg101.github.io/CCC/mb3-1/tv))

How every class works, breadboard tips, and how to ask for help: [the course page](students.md).

### Out of the screen, into the real world
So far everything has happened on the micro:bit itself: its screen, buttons, speaker and sensors. But a micro:bit can also control **other things**: lights, buzzers, motors, robots. Along its bottom edge are **pins**. Your code can switch a pin **on** (1) or **off** (0), and whatever is wired to that pin switches on and off with it.

Today you build your first circuits on a **breadboard**. A breadboard is for **prototyping**: trying an idea out quickly, before anyone builds it for real. Nothing is glued or soldered, so you can pull it apart and try again.

### Your kit
- **The breakout board.** The micro:bit's tiny pins are too small for wires. The micro:bit plugs into the breakout's slot, and every pin comes out on a row of metal pins, each labelled with its number. GND is called **0V** on ours.
- **The breadboard.** A board full of holes. Metal strips inside join some holes together:
  - Every **numbered line of five holes** is joined: f to j in the top half, a to e in the bottom half.
  - The **gap** in the middle splits the top half from the bottom half.
  - The long **+** and **−** lines along the edges are joined all the way along. We use the **−** line for 0V.
  - Every hole has a name: its letter and number, like **h3**.
- **Jumper wires** join the breakout's pins to the breadboard.

![Inside a breadboard: each numbered line of five holes is joined, the gap splits the two halves, and the + and − lines along the edges are joined all the way along.](diagrams/breadboard_inside.png)

**A circuit is a loop.** Electricity flows out of a pin, through your parts, and back to **0V**. A gap anywhere in the loop, and nothing works.

### LED tips (read this first!)
- An LED only works **one way round**. The **long leg** goes towards the pin. The **short leg** (on the flat side) goes towards **0V**.
- The **resistor** stops too much electricity going through the LED. It can go either way round.
- LED not lighting? Flip it round before you change anything else!

### Quick win: blink one LED
You need: a red LED, a resistor and 2 jumper wires.

![Wiring diagram: the micro:bit plugged into the Kitronik breakout. A jumper wire from pin 0 to j3, next to the red LED's long leg in h3, and one from 0V to the minus line. A resistor goes from i4, the LED's short leg's line, up to the minus line.](diagrams/one_led.png)

1. Push the **red** LED into **h3** and **h4**, long leg on the left (in h3).
2. Put a resistor from **i4** up to the **− line** at the top.
3. Jumper wires: pin **0** → **j3**, and **0V** → the **− line**.
4. In MakeCode, find the **Pins** blocks under **Advanced**. Build:
   - **forever** → **digital write pin P0 to 1** → **pause 500 ms** → **digital write pin P0 to 0** → **pause 500 ms**
5. Try it in the simulator (it shows pin 0 switching), then download it. Blinking? You just controlled the real world with code!

**Change it:** make it blink faster. Flash like a lighthouse: a short flash, then a long gap.

### Then: your own button
Add a button, and press **your** button instead of the micro:bit's.

![Wiring diagram: the red LED as before, with 0V to the minus line. A button sits across the middle gap in e20, f20, e22 and f22. A jumper wire from pin 8 to j20, and a short wire from j22 to the minus line.](diagrams/led_and_button.png)

1. Push the button across the **middle gap**, with its legs in **e20**, **f20**, **e22** and **f22**. Press it firmly in.
2. Jumper wires: pin **8** → **j20**, and a short one from **j22** to the **− line**.
3. Build this:
   - **on start** → **set pull pin P8 to up**
   - **forever** → **if digital read pin P8 = 0 then** **digital write pin P0 to 1**, **else** **digital write pin P0 to 0**
4. Download it, and press your button.

Why **= 0**? "Pull up" makes pin 8 read **1** on its own. Pressing the button joins pin 8 to 0V, so it reads **0**.

### Change it
- Make the LED go **off** when you press, and on when you let go.
- Show a picture on the micro:bit's screen while the button's pressed.
- Count the presses, and show the number on the screen.

### Challenge
- One press turns the LED on, the next press turns it off (hint: a variable that remembers if it's on).
- Morse code: the button flashes the LED **and** plays a beep while you hold it.
- A **landing light:** one press turns the LED on for 5 seconds, then it switches itself off.

### Download it to your micro:bit
Try your code in the simulator first, then:
1. Plug the USB cable into the micro:bit, in its slot on the breakout board.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is running on the real micro:bit, and your circuit!
4. Changed your code? Download it again.

---

[All weeks](students.md) · [Week 2 →](week_2.md)
