# micro:bits: Python Inventors
## Week 4: A Screen Full of Words
Week 4 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-inv-4](https://mtg101.github.io/CCC/mb-inv-4)** ([TV version](https://mtg101.github.io/CCC/mb-inv-4/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

The micro:bit's screen is 25 lights. Today you add a real screen, 128 dots across and 64 down, and make a dashboard: words and numbers together, like real programs show.

### Quick win: say hello
A helper has already fitted pins 19 and 20 on your breakout: the screen needs those two.

![Wiring diagram: the micro:bit in the Kitronik breakout. 0V to j24 (the screen's GND), 3V to j25 (VCC), pin 19 to j26 (SCL) and pin 20 to j27 (SDA). The screen's pins are in f24 to f27, with the screen lying over the bottom half of the breadboard.](diagrams/oled.png)

1. **Build:** take everything else off the breadboard. **Read the labels on your screen's pins first:** the order here is GND, VCC, SCL, SDA. If yours is different, ask a helper: GND and VCC the wrong way round can break the screen.
2. Push the screen's pins into **f24** to **f27**. **0V** → **j24** (GND), **3V** → **j25** (VCC), pin **19** → **j26** (SCL), pin **20** → **j27** (SDA).
3. **Code:** click **Extensions**, search **oled**, and add **SSD1306_OLED**. Then:

```python
OLED.init(128, 64)
OLED.write_string_new_line("Hello!")
```

4. Download it. **The simulator won't show the screen,** so download after every change this week.

**Nothing on the screen?** Circuit or code? Add `basic.show_icon(IconNames.YES)` after `OLED.init`: if the tick shows but the screen stays dark, your code is running, so check the screen's four wires against its labels. No tick? The code stopped: look for a red line.

### Then: a dashboard
Put the knob back from Week 2 (on pin 1: **3V** → **j19**, pin **1** → **j21**, **j23** → the **− line**, with its legs in **f19**, **f21** and **f23**). Now show three things at once, each with a label:

```python
OLED.init(128, 64)

def on_forever():
    knob = pins.analog_read_pin(AnalogPin.P1)
    OLED.clear()
    OLED.write_string_new_line("Knob: " + str(knob))
    OLED.write_string_new_line("Temp: " + str(input.temperature()) + " C")
    OLED.write_string_new_line("Light: " + str(input.light_level()))
    basic.pause(500)
basic.forever(on_forever)
```

- `"Knob: "` is a **string**: text, in quotes. `knob` is a **number**.
- `str(knob)` turns the number into text, and `+` joins the bits of text together. Python won't join text and a number without it. Try taking `str()` out and see what MakeCode says.

### Change it
- Add a fourth line: how long the micro:bit's been on, `input.running_time() // 1000`, in seconds.
- Cover the micro:bit's light sensor (the LED screen) with your hand. Which number changes?
- Show **"Too hot!"** when the temperature is over 25 (use `if`).

### Challenges: more on the screen
They get harder as you go down.
1. **Draw the knob as a bar:** `OLED.draw_line(0, 50, knob // 8, 50)`. Why divide by 8? (Hint: the screen is 128 dots across.)
2. **Draw a picture** with `OLED.draw_rectangle()` and `OLED.draw_circle()`: x goes from 0 to 127, y from 0 to 63. A house? A face? A robot?
3. **Hottest and coldest:** remember the highest and lowest temperature since it was switched on, and show them under the temperature. (Hint: two variables, and `if` the new one's bigger.)
4. **A stopwatch:** **A** starts it, **B** stops it, and the screen shows the time.
5. **A graph:** draw the knob's value as a line going across the screen, one step to the right every half a second, like a heart monitor. When it reaches the right-hand edge, clear the screen and start again at the left.
6. **A menu:** the screen shows three choices (Knob, Temp, Light). **A** moves an arrow down the list, and **B** picks one and shows just that, big. (Hint: a variable for which line the arrow's on, and `% 3` to go back to the top.)

### More to try
Still going? Pick any of these: they're not in order. Some use the micro:bit's own sensors, and some need another pair.
- **A name badge:** your name in the middle of the screen, with a rectangle round it as a frame. Then make the frame flash.
- **A spirit level:** a dot on the screen that rolls the way you tilt the micro:bit, using `input.acceleration(Dimension.X)` and `Dimension.Y`. Draw a circle in the middle: can you keep the dot in it?
- **A quiz:** a question on the screen, **A** for true and **B** for false, and a score at the end. Write five questions, in a list.
- **A dice you can see:** shake it, and draw the dots of a dice with `OLED.draw_circle()`, the way a real dice looks.
- **A clock:** count the time since it started, as minutes and seconds, like `2:07`. (Hint: `// 60` and `% 60`. What goes wrong at 2:7, and how do you add the 0?)
- **A sound meter:** a bar across the screen that grows with `input.sound_level()`, like a music studio.
- **Messages on the big screen** (with another pair): send words by radio, and show them on each other's screens.

### Big challenge: the Game of Life
The screen is a grid of 16 squares across and 8 down. Each square is either alive or empty. Every step, each square counts how many of the 8 squares around it are alive:
- **Alive with 2 or 3 neighbours:** it stays alive.
- **Empty with exactly 3 neighbours:** a new one is born.
- **Anything else:** it's empty next time (too lonely, or too crowded).

That's all the rules there are, but watch what happens: shapes that wobble, shapes that crawl across the screen, and whole cities that grow and die. A mathematician called John Conway invented it in 1970. **A** starts again with a new random screen.

```python
W = 16
H = 8
cells: List[number] = []

def random_start():
    global cells
    cells = []
    for i in range(W * H):
        cells.append(randint(0, 1))

def neighbours(x: number, y: number):
    count = 0
    for dy in range(3):
        for dx in range(3):
            if dx != 1 or dy != 1:
                nx = (x + dx - 1 + W) % W
                ny = (y + dy - 1 + H) % H
                count += cells[ny * W + nx]
    return count

def next_step():
    global cells
    new_cells: List[number] = []
    for y in range(H):
        for x in range(W):
            n = neighbours(x, y)
            if n == 3 or (n == 2 and cells[y * W + x] == 1):
                new_cells.append(1)
            else:
                new_cells.append(0)
    cells = new_cells

def draw():
    OLED.clear()
    for y in range(H):
        for x in range(W):
            if cells[y * W + x] == 1:
                OLED.draw_rectangle(x * 8, y * 8, x * 8 + 6, y * 8 + 6)

def on_button_pressed_a():
    random_start()
input.on_button_pressed(Button.A, on_button_pressed_a)

OLED.init(128, 64)
random_start()

def on_forever():
    draw()
    next_step()
    basic.pause(200)
basic.forever(on_forever)
```

- All the squares live in one long list, `cells`: square (x, y) is at `y * W + x`.
- The `% W` makes the edges wrap round: a shape that crawls off the right comes back on the left.
- **Change it:** start with fewer squares alive (hint: `randint(0, 3)`, and only append 1 when it's 0). Does it last longer?
- **Change it:** make the rules different. What if a square is born with 3 **or 6** neighbours?
- **Want the simulator?** Set `W` and `H` to 5, and draw on the micro:bit's own 25 lights instead: `led.plot(x, y)` for alive, `led.unplot(x, y)` for empty. On a grid that small it dies quickly: can you find a starting pattern that keeps going?

### Download it to your micro:bit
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

[← Week 3](week_3.md) · [All weeks](students.md) · [Week 5 →](week_5.md)
