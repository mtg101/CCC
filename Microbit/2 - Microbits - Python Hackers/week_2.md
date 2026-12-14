# micro:bits: Python Hackers
## Week 2: A Screen of Your Own
Week 2 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-hack-2](https://mtg101.github.io/CCC/mb-hack-2)** ([TV version](https://mtg101.github.io/CCC/mb-hack-2/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

**Asking for help?** Say what you're trying to do and what happens instead, like "the micro:bit shows the tick, but the screen stays blank", not just "it's broken".

The micro:bit's screen is 25 lights. Today you add a real screen, 128 dots across and 64 down, a **distance sensor** that measures with sound, and a **game controller** built out of buttons: then you draw, and make games.

### Start here: say hello
An assistant has already fitted pins 19 and 20 on your breakout: the screen needs those two.

![Wiring diagram: the micro:bit in the Kitronik breakout. 0V to j24 (the screen's GND), 3V to j25 (VCC), pin 19 to j26 (SCL) and pin 20 to j27 (SDA). The screen's pins are in f24 to f27, with the screen lying over the bottom half of the breadboard.](diagrams/oled.png)

1. **Build:** take everything else off the breadboard. **Read the labels on your screen's pins first:** the order here is GND, VCC, SCL, SDA. If yours is different, ask an assistant: GND and VCC the wrong way round can break the screen.
2. Push the screen's pins into **f24** to **f27**. **0V** → **j24** (GND), **3V** → **j25** (VCC), pin **19** → **j26** (SCL), pin **20** → **j27** (SDA).
3. **Code:** click **Extensions**, search **oled**, and add **SSD1306_OLED**. Then:

```python
OLED.init(128, 64)
OLED.write_string_new_line("Hello!")
```

4. [Download it](#download-it-to-your-microbit). **The simulator won't show the screen,** so download after every change today.

**Nothing on the screen?** Circuit or code? Add `basic.show_icon(IconNames.YES)` after `OLED.init`: if the tick shows but the screen stays dark, your code is running, so check the screen's four wires against its labels. No tick? The code stopped: look for a red line.

### Then: words and numbers
Show three of the micro:bit's own sensors at once, each with a label, like a car's dashboard:

```python
OLED.init(128, 64)

def on_forever():
    OLED.clear()
    OLED.write_string_new_line("Temp: " + str(input.temperature()) + " C")
    OLED.write_string_new_line("Light: " + str(input.light_level()))
    OLED.write_string_new_line("Tilt: " + str(input.acceleration(Dimension.X)))
    basic.pause(500)
basic.forever(on_forever)
```

- `"Temp: "` is a **string**: text, in quotes. `input.temperature()` is a **number**.
- `str()` turns the number into text, and `+` joins the bits of text together. Python won't join text and a number without it. Try taking `str()` out and see what MakeCode says.

### Then: how far away?
A **distance sensor** works like a bat: it sends out a click of sound too high for you to hear (**ultrasound**), and times how long the echo takes to come back. Parking sensors on cars, automatic doors and robots all do this.

![The distance sensor clicks out a ping of ultrasound towards your hand, and times how long the echo takes to come back. Twice as long means twice as far.](ideas/echo.png)

![Wiring diagram: the screen as before in f24 to f27. The distance sensor stands up in f10 to f13 (VCC, TRIG, ECHO, GND), facing out over the bottom half. A wire from i25 to j10, pin 1 to j11, pin 2 to j12, and the breakout's second 0V pin to j13.](diagrams/distance_screen.png)

1. **Build:** leave the screen in. **Read the labels on the sensor's pins:** the order here is VCC, TRIG, ECHO, GND. Push its pins into **f10** to **f13**, standing up, its two "eyes" facing out over the bottom of the breadboard.
2. A wire from **i25** to **j10** (VCC): the sensor shares the screen's 3V. Pin **1** → **j11** (TRIG), pin **2** → **j12** (ECHO), and the breakout's second **0V** pin → **j13** (GND).
3. **Code:** click **Extensions**, search **sonar**, and add it. Then:

```python
OLED.init(128, 64)

def on_forever():
    distance = sonar.ping(DigitalPin.P1, DigitalPin.P2, PingUnit.CENTIMETERS)
    OLED.clear()
    OLED.write_string_new_line("Distance: " + str(distance) + " cm")
    basic.pause(200)
basic.forever(on_forever)
```

Move your hand towards it and away. Try a book, a wall, a jumper: which echo best? It reads **0** when no echo comes back (too far, or something soft and fluffy).

**Make it a parking sensor:** add this inside the loop, after the screen. The closer you get, the higher the beep:

```python
    if distance > 0 and distance < 30:
        music.play_tone(1000 - distance * 25, music.beat(BeatFraction.SIXTEENTH))
```

When it works, **take the distance sensor and its wires out** (keep the screen in): the controller needs those holes. Put the sensor back in the box carefully: it's back in Week 4 as a burglar's tripwire.

### Then: build a game controller
Every games controller is just buttons, each wired to its own pin. Build one with four, like arrow keys.

1. **Build:** leave the screen in (the distance sensor's out). Four buttons across the middle gap, each with its legs in rows **e** and **f**: **left** in columns **2** and **4**, **up** in **7** and **9**, **down** in **12** and **14**, **right** in **17** and **19**. Press them firmly in.

   ![Step 1 of 3: the screen as before, and four buttons across the middle gap: left in columns 2 and 4, up in 7 and 9, down in 12 and 14, right in 17 and 19.](diagrams/controller_step1.png)

2. Pin **13** → **j2** (left), pin **14** → **j7** (up), pin **15** → **j12** (down), pin **16** → **j17** (right).

   ![Step 2 of 3: pin 13 to j2, pin 14 to j7, pin 15 to j12 and pin 16 to j17, one wire to each button. The screen's wires are faded: they're already in.](diagrams/controller_step2.png)

3. A short wire from the other side of each button to the **− line**: **j4**, **j9**, **j14** and **j19**. Then the breakout's second **0V** pin → the **− line**.

   ![Step 3 of 3: short wires from j4, j9, j14 and j19 to the top minus line, and the breakout's second 0V pin to the minus line. This is the finished controller.](diagrams/controller_step3.png)

4. **Code:** test every button before you make a game with them:

```python
OLED.init(128, 64)
for p in [DigitalPin.P13, DigitalPin.P14, DigitalPin.P15, DigitalPin.P16]:
    pins.set_pull(p, PinPullMode.PULL_UP)

def pressed(pin):
    return pins.digital_read_pin(pin) == 0

def on_forever():
    if pressed(DigitalPin.P13):
        basic.show_arrow(ArrowNames.WEST)
    elif pressed(DigitalPin.P14):
        basic.show_arrow(ArrowNames.NORTH)
    elif pressed(DigitalPin.P15):
        basic.show_arrow(ArrowNames.SOUTH)
    elif pressed(DigitalPin.P16):
        basic.show_arrow(ArrowNames.EAST)
    else:
        basic.clear_screen()
basic.forever(on_forever)
```

Press each button: the micro:bit shows its arrow. One doesn't? Circuit or code: check that button's two wires, hole by hole.

- **Pull up**, like the crossing button last week: each pin reads **1**, and **0** while you press.
- `pressed()` is your own function that **returns** an answer, `True` or `False`, so `if pressed(DigitalPin.P13):` reads like English.

### Then: an Etch-a-Sketch
A drawing toy: the buttons move a pen around the screen, leaving a line behind it. Change `on_forever` to this:

```python
x = 64
y = 32

def on_forever():
    global x, y
    if pressed(DigitalPin.P13):
        x -= 1
    if pressed(DigitalPin.P16):
        x += 1
    if pressed(DigitalPin.P14):
        y -= 1
    if pressed(DigitalPin.P15):
        y += 1
    x = Math.constrain(x, 0, 127)
    y = Math.constrain(y, 0, 63)
    OLED.draw_line(x, y, x, y)
basic.forever(on_forever)
```

- `x` goes across (0 to 127), `y` goes **down** (0 at the top, 63 at the bottom), so **up** is `y -= 1`.
- `Math.constrain` keeps the pen on the screen: it never goes below 0 or past the edge.
- `global x, y` means "the `x` and `y` up at the top", so the pen remembers where it was.

**Hold two buttons:** up and right together draws a diagonal. Why? (Each `if` is checked, one after the other.)

### Then: tilt to draw
The micro:bit is a controller too: it knows which way it's tilted. Add this inside `on_forever`, before the `constrain` lines:

```python
    x += input.acceleration(Dimension.X) // 300
    y += input.acceleration(Dimension.Y) // 300
```

Tilt the whole breadboard gently. `acceleration` goes from about −1023 to 1023, so `// 300` turns it into a small step: −3 to 3.

### Change it
- Make the pen move 2 dots at a time. Faster? Smoother?
- Press **A** to clear the screen (`OLED.clear()`) and start a new drawing.
- Show a fourth line on the dashboard: how long the micro:bit's been on, `input.running_time() // 1000`, in seconds.
- Make the tilt gentler or stronger. Which number?
- Make the parking sensor show **STOP!** when you're closer than 5 cm.

### Challenges: more on the screen
They get harder as you go down.
1. **Draw a picture** with `OLED.draw_rectangle()` and `OLED.draw_circle()`: x goes from 0 to 127, y from 0 to 63. A house? A face? A robot?
2. **Hottest and coldest:** remember the highest and lowest temperature since it was switched on, and show them under the temperature. (Hint: two variables, and `if` the new one's bigger.)
3. **A pen that lifts:** press **B** to lift the pen (it moves without drawing) and press it again to put it down. Show a small cross where the pen is when it's up.
4. **A menu:** the screen shows three choices (Draw, Dashboard, Game). **Down** moves an arrow down the list, and **right** picks one. (Hint: a variable for which line the arrow's on, and `% 3` to go back to the top.)
5. **Catch:** a basket (a short line) along the bottom moves with left and right. A dot falls from the top: catch it, and it falls again from somewhere new. Keep score.
6. **A maze:** draw a maze with lines, and steer a dot from the start to the end. Touch a wall, and you go back to the start. (Hint: remember where the walls are as rectangles, and check before you move.)
7. **Snake:** a snake that keeps moving the way you last pressed, getting longer each time it eats a dot. Hit yourself, and it's game over. (Hint: keep the snake's squares in a list; each step, add a new head and remove the tail.)

### More to try
Still going? Pick any of these: they're not in order. Some use the micro:bit's own sensors, and some need another pair.
- **A name badge:** your name in the middle of the screen, with a rectangle round it as a frame. Then make the frame flash.
- **A spirit level:** a circle in the middle of the screen, and a dot that rolls the way you tilt. Can you keep the dot in the circle?
- **A quiz:** a question on the screen, **left** for true and **right** for false, and a score at the end. Write five questions, in a list.
- **A dice you can see:** shake it, and draw the dots of a dice with `OLED.draw_circle()`, the way a real dice looks.
- **A clock:** count the time since it started, as minutes and seconds, like `2:07`. (Hint: `// 60` and `% 60`. What goes wrong at 2:7, and how do you add the 0?)
- **A sound meter:** a bar across the screen that grows with `input.sound_level()`, like a music studio.
- **Messages on the big screen** (with another pair): send words by radio, and show them on each other's screens. (That's Week 5's big idea: you're ahead!)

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
                OLED.draw_filled_circle(x * 8 + 3, y * 8 + 3, 3)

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

- All the squares live in one long list, `cells`: square (x, y) is at `y * W + x`. Each live square is drawn as a dot, 8 screen dots across.
- The `% W` makes the edges wrap round: a shape that crawls off the right comes back on the left.
- **Change it:** start with fewer squares alive (hint: `randint(0, 3)`, and only append 1 when it's 0). Does it last longer?
- **Change it:** make the rules different. What if a square is born with 3 **or 6** neighbours?
- **Draw your own start:** use your controller to move a cursor round the grid, and **A** to make a square alive, then press **B** to set it going.

### Download it to your micro:bit
1. Plug the USB cable into the micro:bit, in its slot on the breakout board.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is running on the real micro:bit, and your circuit!
4. Changed your code? Download it again.

### Before you go
- Unplug the USB cable, then put every part back in the kit box (count the buttons!), so it's all there next week.
- **Show your family** at pickup: tell them what you built, and open your **Share** link at home to show them your code.
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, or copy the **link** onto paper. It opens in MakeCode at home, no account needed. More: [Keeping your projects](../saving.md).

---

[← Week 1](week_1.md) · [All weeks](students.md) · [Week 3 →](week_3.md)
