# micro:bits: Python Inventors
## Week 1: Traffic Lights in Python
Week 1 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-inv-1](https://mtg101.github.io/CCC/mb-inv-1)** ([TV version](https://mtg101.github.io/CCC/mb-inv-1/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

You work in pairs: one of you builds the circuit, the other types the Python, then you swap for the next step.

### Out of the screen, into the real world
In Blocks to Python you clipped a fruit piano and a light strip onto the micro:bit's **pins**. Now you build your own circuits for them. Your code can switch a pin **on** (1) or **off** (0), and whatever is wired to that pin switches on and off with it. Lights, buzzers, motors, robots: they all work like this.

You build them on a **breadboard**. A breadboard is for **prototyping**: trying an idea out quickly, before anyone builds it for real. Nothing is glued or soldered, so you can pull it apart and try again.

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

### Quick win: blink an LED, in Python
![Wiring diagram: the micro:bit plugged into the Kitronik breakout. A jumper wire from pin 0 to j3, next to the red LED's long leg in h3, and one from 0V to the minus line. A resistor goes from i4 up to the minus line.](diagrams/one_led.png)

1. **Build:** the red LED's long leg in **h3**, short leg in **h4**. A resistor from **i4** up to the **− line**. Jumper wires: pin **0** → **j3**, and **0V** → the **− line**.
2. **Code:** start a **New Project**, click **Python** at the top, and type:

```python
def on_forever():
    pins.digital_write_pin(DigitalPin.P0, 1)
    basic.pause(500)
    pins.digital_write_pin(DigitalPin.P0, 0)
    basic.pause(500)
basic.forever(on_forever)
```

3. Try it in the simulator: pin 0 lights up on and off. Then download it. Your LED blinks!

`1` is on, `0` is off. In Blocks, that's the **digital write** block. Click **Blocks** at the top to check.

### Main build: traffic lights, with a function
![Wiring diagram: jumper wires from pins 0, 1 and 2 to the red, amber and green LEDs' long legs, and from 0V to the minus line. Each LED's short leg has a resistor up to the minus line.](diagrams/traffic_lights.png)

1. **Build:** add **amber** in h10 and h11, and **green** in h16 and h17. Resistors from **i11** and **i17** up to the **− line**. Pin **1** → **j10**, pin **2** → **j16**.
2. **Code:** setting three pins every time is a lot of typing. So make your own command, a **function**, that sets all three lights and waits:

```python
def lights(red, amber, green, wait):
    pins.digital_write_pin(DigitalPin.P0, red)
    pins.digital_write_pin(DigitalPin.P1, amber)
    pins.digital_write_pin(DigitalPin.P2, green)
    basic.pause(wait)

def on_forever():
    lights(1, 0, 0, 3000)
    lights(1, 1, 0, 1000)
    lights(0, 0, 1, 3000)
    lights(0, 1, 0, 1000)
basic.forever(on_forever)
```

UK traffic lights go **red** → **red and amber** → **green** → **amber**. One function, four lines, and it reads like the real thing.

### Then: a crossing button
![Wiring diagram: the three traffic light LEDs as before, plus a button across the middle gap in e20, f20, e22 and f22. A jumper wire from pin 8 to j20, a short wire from j22 to the minus line, and 0V to the minus line.](diagrams/crossing.png)

1. **Build:** the button across the middle gap, in **e20**, **f20**, **e22** and **f22**. Pin **8** → **j20**, and a short wire from **j22** to the **− line**.
2. **Code:** keep your `lights` function, and change the rest:

```python
pins.set_pull(DigitalPin.P8, PinPullMode.PULL_UP)
pins.set_audio_pin_enabled(False)

def on_forever():
    lights(0, 0, 1, 0)
    if pins.digital_read_pin(DigitalPin.P8) == 0:
        lights(0, 1, 0, 2000)
        lights(1, 0, 0, 0)
        basic.show_icon(IconNames.STICK_FIGURE)
        for i in range(5):
            music.play_tone(880, 200)
            basic.pause(300)
        basic.clear_screen()
        lights(1, 1, 0, 1000)
basic.forever(on_forever)
```

- **Pull up** means pin 8 reads **1** until you press the button, which joins it to 0V: then it reads **0**. So `== 0` means "pressed".
- `set_audio_pin_enabled(False)` keeps the beeps on the speaker, not on pin 0, so the red LED doesn't flicker.

### Change it
- Make the green man beep 10 times instead of 5. Which number did you change?
- Make the beeps get faster as the time to cross runs out. (Hint: the pause can use `i`.)
- Show a countdown on the screen while it's safe to cross: `basic.show_number(5 - i)`.

### Challenge
- A **wait for green:** after someone presses the button, keep the lights green for 3 more seconds first, like a real crossing.
- **Two functions:** make `crossing()` its own function, so `on_forever` is just a few lines that read like English.
- Make another country's traffic lights. Do they go in the same order?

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

[All weeks](students.md) · [Week 2 →](week_2.md)
