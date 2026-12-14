# micro:bits: Python Hackers
## Week 1: Lights, Buttons and Knobs
Week 1 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-hack-1](https://mtg101.github.io/CCC/mb-hack-1)** ([TV version](https://mtg101.github.io/CCC/mb-hack-1/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

**Asking for help?** Say what you're trying to do and what happens instead, like "the red light comes on, but the green one never does", not just "it's broken".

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

### Start here: blink an LED, in Python
![Wiring diagram: the micro:bit plugged into the Kitronik breakout. A jumper wire from pin 0 to j3, next to the red LED's long leg in h3, and one from 0V to the minus line. A resistor goes from i4 up to the minus line.](diagrams/one_led.png)

1. **Build:** the red LED's long leg in **h3**, short leg in **h4**. A resistor from **i4** up to the **− line**. Jumper wires: pin **0** → **j3**, and **0V** → the **− line**.
2. **Code:** start a **New Project**, and switch to **Python** at the top (if the switch says **JavaScript**, click the arrow ▾ next to it and pick **Python**). Type:

```python
def on_forever():
    pins.digital_write_pin(DigitalPin.P0, 1)
    basic.pause(500)
    pins.digital_write_pin(DigitalPin.P0, 0)
    basic.pause(500)
basic.forever(on_forever)
```

3. Try it in the simulator: pin 0 lights up on and off. Then download it (steps at the [bottom of the page](#download-it-to-your-microbit)). Your LED blinks!

`1` is on, `0` is off. In Blocks, that's the **digital write** block. Click **Blocks** at the top to check.

### Then: traffic lights, with a function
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

### Circuit or code? Finding the problem
When something doesn't work, there are two places the bug can be: the **circuit** or the **code**. Find out which before you change anything, or you might "fix" the bit that was right.
1. **Is the code right? Use the simulator.** It draws the micro:bit's pins, and lights up each one your code switches on. Pin lights up in the simulator but your LED doesn't? The code's fine: it's the circuit.
2. **Is the circuit right? Use code you know works.** Go back to the Start here step's blink program, change `P0` to the pin of the LED that won't light, and [download it](#download-it-to-your-microbit). It blinks? The circuit's fine: it's your code. Still dark? It's the circuit: flip the LED, then check every leg and wire against the diagram, hole by hole.
3. **What does the micro:bit see?** For the button, add this line inside `on_forever`:

   ```python
       serial.write_value("button", pins.digital_read_pin(DigitalPin.P8))
   ```

   [Download it](#download-it-to-your-microbit), leave the cable in, and click **Show data** (the **Device** one, for your real micro:bit) under the simulator. A graph appears: press the button and watch it drop from 1 to 0. No change? The button's not wired to pin 8 and 0V. (This is the same idea as `print` in Blocks to Python: make the program tell you what it's doing.)

Programmers call this **debugging**, and it's most of the job. The trick is the same every time: don't guess, **test one thing at a time**.

### Then: a knob that mixes colours
So far your pins have been on (1) or off (0). Now they go in between, from **0** to **1023**, and you mix any colour you like with a **knob** and an **RGB LED**: three tiny lights in one, **r**ed, **g**reen and **b**lue.

![Wiring diagram: an RGB LED with its four legs in d8 to d11, in the order red, minus (the longest), green, blue. Pin 13 to j8, pin 14 to j10 and pin 15 to j11, each with a resistor jumping the gap to the colour's leg. A short wire from a9 to the bottom minus line, and a long one joining the bottom minus line to the top one. A knob with its three legs in f19, f21 and f23: 3V to j19, pin 1 to j21 (the middle leg), and j23 to the minus line.](diagrams/rgb_knob.png)

1. **Build:** take the traffic lights, their resistors and the button out (keep 0V to the **− line**).
2. **The knob:** its three legs in **f19**, **f21** and **f23**. **3V** → **j19**, pin **1** → **j21** (the middle leg), and a short wire from **j23** to the **− line**.
3. **The RGB LED:** its legs in **d8** to **d11**: red, then **−** (the longest leg), then green, then blue. A resistor from each colour's line across the gap: **h8** to **e8**, **h10** to **e10**, **h11** to **e11**. Pins **13**, **14** and **15** → **j8**, **j10** and **j11**. A short wire from **a9** to the bottom **− line**, and a long one joining the two − lines.
4. **Code:** a function that sets all three colours at once:

```python
def colour(red, green, blue):
    pins.analog_write_pin(AnalogPin.P13, red)
    pins.analog_write_pin(AnalogPin.P14, green)
    pins.analog_write_pin(AnalogPin.P15, blue)

def on_forever():
    knob = pins.analog_read_pin(AnalogPin.P1)
    colour(knob, 0, 1023 - knob)
    serial.write_value("knob", knob)
basic.forever(on_forever)
```

5. Turn the knob: red fades to purple, then blue. (In the simulator, drag pin 1 to turn it.)

- `knob` is a **variable**: a name for a number. Here it's whatever the knob says, from 0 to 1023.
- `1023 - knob` goes **down** as the knob goes **up**, so one colour fades out as the other fades in.
- Click **Show data** to watch the knob as a graph, the same trick as the button.

**This is how every colour screen works.** Every dot on a phone, laptop or TV is three tiny lights, red, green and blue, and how much of each it shows makes every colour you see.

### Change it
- Make the green man beep 10 times instead of 5. Which number did you change?
- Show a countdown on the micro:bit's screen while it's safe to cross: `basic.show_number(5 - i)`.
- Try `colour(1023, 1023, 0)`, `colour(1023, 0, 1023)`, and all three at 1023. What colours do you get?
- Make the knob fade from green to red instead.

### Challenges: more lights
They get harder as you go down.
1. **A wait for green:** after someone presses the button, keep the lights green for 3 more seconds first, like a real crossing.
2. **SOS:** flash the red LED in Morse code: three short, three long, three short. Write two functions, `dot()` and `dash()`, and use them nine times.
3. **A mood light:** press **A** for a random colour, with `randint(0, 1023)` for each of the three.
4. **A traffic light in one LED:** your `lights` sequence, using `colour()` instead. What's amber?
5. **A breathing light:** with no knob, fade the RGB LED slowly up and then down, over and over, like a sleeping laptop. Two `for` loops: one going up, one coming down (`1023 - i`).
6. **Pick a colour with the buttons:** **A** chooses which colour the knob controls (red, then green, then blue: show R, G or B on the screen), so the knob can mix any colour. (Hint: a variable that remembers which one, and `global`.)
7. **Find the secret colour:** the micro:bit picks a secret number from 0 to 1023. As you turn the knob, the LED goes blue when you're far away and red when you're close. Press **B** when you think you've found it. (Hint: `abs(knob - secret)` is how far away you are, either way.)

### More to try
Still going? Pick any of these: they're not in order. Some use the micro:bit's own sensors, and some need another pair.
- **Count in binary:** your three traffic light LEDs can show any number from 0 to 7, the way computers count: green is 1, amber is 2, red is 4, and you add up the ones that are on. Make button **A** count up, one each press. What's 5? What comes after 7?
- **A night mode:** at night, real lights sometimes just flash amber. If `input.light_level()` is below 30, flash amber only. Test it by covering the micro:bit with your hand.
- **Clap for the green man:** use the micro:bit's microphone instead of the button: `input.on_sound(DetectedSound.LOUD, ...)`.
- **A thermometer light:** the RGB LED goes from blue when it's cold to red when it's warm, using `input.temperature()`. Hold the micro:bit in your hands to warm it up.
- **A knob instrument:** the knob picks a note: `music.play_tone(200 + knob, 100)`. Then make it play only the notes of a scale, using a list of notes and `knob // 128` to pick one of 8.
- **A combination lock:** turn the knob to three secret numbers in turn (show the number on the screen as you turn), pressing **A** at each one. All three right? The RGB LED goes green.
- **Remote colour** (with another pair): your knob sets the colour of **their** RGB LED, by radio, and theirs sets yours. Agree a radio group first.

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

[All weeks](students.md) · [Week 2 →](week_2.md)
