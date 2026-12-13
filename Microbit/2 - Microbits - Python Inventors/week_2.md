# micro:bits: Python Inventors
## Week 2: Knobs and Colours
Week 2 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-inv-2](https://mtg101.github.io/CCC/mb-inv-2)** ([TV version](https://mtg101.github.io/CCC/mb-inv-2/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

Last week your pins were on (1) or off (0). Today they go in between, from **0** to **1023**, and you mix any colour you like.

### Quick win: the knob on a bar graph
![Wiring diagram: the red LED on pin 0. A knob (potentiometer) with its three legs in f19, f21 and f23. 3V to j19, pin 1 to j21 (the middle leg), and a short wire from j23 to the minus line.](diagrams/knob.png)

1. **Build:** keep the red LED on pin 0 (take amber, green and the button out). Push the knob's three legs into **f19**, **f21** and **f23**. **3V** → **j19**, pin **1** → **j21** (the middle leg), and a short wire from **j23** to the **− line**.
2. **Code:**

```python
def on_forever():
    knob = pins.analog_read_pin(AnalogPin.P1)
    led.plot_bar_graph(knob, 1023)
basic.forever(on_forever)
```

3. In the simulator, drag pin 1 to try it. Then download, and turn your knob: the bar graph follows it!

`knob` is a **variable**: a name for a number. Here it's whatever the knob says, from 0 to 1023.

**Watch the numbers as a graph:** add `serial.write_value("knob", knob)` inside `on_forever`. Click **Show data** under the simulator (**Simulator** to watch the simulator's pin, **Device** for your real micro:bit, with the cable in). Turn the knob slowly, then fast. It's the same trick as last week's "circuit or code?": make the program tell you what it sees.

### Then: a dimmer, then any colour
1. **A dimmer:** add a line inside `on_forever`, and the knob sets the LED's brightness:

```python
    pins.analog_write_pin(AnalogPin.P0, knob)
```

2. **Now the RGB LED.** It's three tiny LEDs in one: **r**ed, **g**reen and **b**lue. Take out the red LED, its resistor and the pin 0 wire. Leave the knob in.

![Wiring diagram: an RGB LED with its four legs in d8 to d11, in the order red, minus (the longest), green, blue. Pin 13 to j8, pin 14 to j10 and pin 15 to j11, each with a resistor jumping the gap to the colour's leg. A short wire from a9 to the bottom minus line, and a long one joining the bottom minus line to the top one. The knob is still on pin 1.](diagrams/rgb_knob.png)

3. **Build:** the RGB LED's legs in **d8** to **d11**: red, then **−** (the longest leg), then green, then blue. A resistor from each colour's line across the gap: **h8** to **e8**, **h10** to **e10**, **h11** to **e11**. Pins **13**, **14** and **15** → **j8**, **j10** and **j11**. A short wire from **a9** to the bottom **− line**, and a long one joining the two − lines.
4. **Code:** a function that sets all three colours at once:

```python
def colour(red, green, blue):
    pins.analog_write_pin(AnalogPin.P13, red)
    pins.analog_write_pin(AnalogPin.P14, green)
    pins.analog_write_pin(AnalogPin.P15, blue)

def on_forever():
    knob = pins.analog_read_pin(AnalogPin.P1)
    colour(knob, 0, 1023 - knob)
basic.forever(on_forever)
```

Turn the knob: red fades to purple, then blue. `1023 - knob` goes **down** as the knob goes **up**, so one colour fades out as the other fades in.

**This is how every colour screen works.** Every dot on a phone, laptop or TV is three tiny lights, red, green and blue, and how much of each it shows makes every colour you see.

### Change it
- Try `colour(1023, 1023, 0)`, `colour(1023, 0, 1023)`, and all three at 1023. What colours do you get?
- Make the knob fade from green to red instead.
- Find your favourite colour, and write down its three numbers.

### Challenges: more colours
They get harder as you go down.
1. **A mood light:** press **A** for a random colour, with `randint(0, 1023)` for each of the three.
2. **A traffic light in one LED:** your Week 1 `lights` sequence, using `colour()` instead. What's amber?
3. **A knob instrument:** the knob picks a note: `music.play_tone(200 + knob, 100)`. Then make it play only the notes of a scale, using a list of notes and `knob // 128` to pick one of 8.
4. **A breathing light:** with no knob, fade the RGB LED slowly up and then down, over and over, like a sleeping laptop. Two `for` loops: one going up, one coming down (`1023 - i`).
5. **A rainbow:** a `for` loop that slowly fades red to green to blue, and round again.
6. **Pick a colour with the buttons:** **A** chooses which colour the knob controls (red, then green, then blue: show R, G or B on the screen), so the knob can mix any colour. (Hint: a variable that remembers which one, and `global`.)
7. **Find the secret colour:** the micro:bit picks a secret number from 0 to 1023. As you turn the knob, the LED goes blue when you're far away and red when you're close. Press **B** when you think you've found it. (Hint: `abs(knob - secret)` is how far away you are, either way.)

### More to try
Still going? Pick any of these: they're not in order. Some use the micro:bit's own sensors, and some need another pair.
- **A thermometer light:** the RGB LED goes from blue when it's cold to red when it's warm, using `input.temperature()`. Hold the micro:bit in your hands to warm it up.
- **A noise light:** the louder the room, the redder the light, using the microphone: `input.sound_level()` goes from 0 to 255. (Multiply by 4 to get up to 1023.)
- **Knob catch:** the knob moves a dot along the bottom row of the micro:bit's screen (`knob // 205` gives 0 to 4). A dot falls from the top: catch it! Keep score.
- **A combination lock:** turn the knob to three secret numbers in turn (show the number on the screen as you turn), pressing **A** at each one. All three right? The RGB LED goes green.
- **Match the colour:** the micro:bit lights the RGB LED a random colour for 3 seconds, then it's up to you: with the knob and buttons, how close can you get?
- **Remote colour** (with another pair): your knob sets the colour of **their** RGB LED, by radio, and theirs sets yours.
- **Two lights, two ways:** keep the red LED on pin 0 as well, and make it bright when the RGB LED is dim, and dim when it's bright.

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

[← Week 1](week_1.md) · [All weeks](students.md) · [Week 3 →](week_3.md)
