# Micro:bit Cheat Sheet
The same instructions written as blocks, MakeCode Python and JavaScript. If something here looks different from your editor, trust the editor!

Can't remember something? Drag the block into your code and see what it writes.

## Showing things
| Block | Python | JavaScript |
|---|---|---|
| show string "Hi" | `basic.show_string("Hi")` | `basic.showString("Hi")` |
| show number 5 | `basic.show_number(5)` | `basic.showNumber(5)` |
| show icon (heart) | `basic.show_icon(IconNames.HEART)` | `basic.showIcon(IconNames.Heart)` |
| clear screen | `basic.clear_screen()` | `basic.clearScreen()` |
| plot x 2 y 2 | `led.plot(2, 2)` | `led.plot(2, 2)` |
| unplot x 2 y 2 | `led.unplot(2, 2)` | `led.unplot(2, 2)` |
| pause 1000 ms | `basic.pause(1000)` | `basic.pause(1000)` |

## Events (when something happens)
| Block | Python | JavaScript |
|---|---|---|
| on start | just write it at the top, no indent | same as Python |
| forever | `def on_forever():`<br>`    ...`<br>`basic.forever(on_forever)` | `basic.forever(function () {`<br>`    ...`<br>`})` |
| on button A pressed | `def on_button_pressed_a():`<br>`    ...`<br>`input.on_button_pressed(Button.A, on_button_pressed_a)` | `input.onButtonPressed(Button.A, function () {`<br>`    ...`<br>`})` |
| on shake | `def on_gesture_shake():`<br>`    ...`<br>`input.on_gesture(Gesture.SHAKE, on_gesture_shake)` | `input.onGesture(Gesture.Shake, function () {`<br>`    ...`<br>`})` |

## Sensors and maths
| Block | Python | JavaScript |
|---|---|---|
| pick random 1 to 6 | `randint(1, 6)` | `randint(1, 6)` |
| temperature (°C) | `input.temperature()` | `input.temperature()` |
| light level | `input.light_level()` | `input.lightLevel()` |
| running time (ms) | `input.running_time()` | `input.runningTime()` |

## Variables, decisions and loops
| Block | Python | JavaScript |
|---|---|---|
| set score to 0 | `score = 0` | `let score = 0` |
| change score by 1 | `score += 1` | `score += 1` |
| if ... else | `if score > 5:`<br>`    ...`<br>`else:`<br>`    ...` | `if (score > 5) {`<br>`    ...`<br>`} else {`<br>`    ...`<br>`}` |
| else if | `elif score > 2:` | `} else if (score > 2) {` |
| = (compare) | `==` | `==` |
| repeat 4 times | `for index in range(4):` | `for (let index = 0; index < 4; index++) {` |
| list | `notes = [262, 294, 330]` | `let notes = [262, 294, 330]` |
| for each value in list | `for note in notes:` | `for (let note of notes) {` |

Changing a variable inside a Python `def`? Put `global score` as the first line inside it.

## Sound and pins
| Block | Python | JavaScript |
|---|---|---|
| play tone 262 Hz for 300 ms | `music.play_tone(262, 300)` | `music.playTone(262, 300)` |
| digital write pin P0 to 1 | `pins.digital_write_pin(DigitalPin.P0, 1)` | `pins.digitalWritePin(DigitalPin.P0, 1)` |

## The OLED screen (kit track)
Add the **SSD1306_OLED** extension first (**Extensions**, search **oled**).

| Block | Python | JavaScript |
|---|---|---|
| initialize OLED with width 128 height 64 | `OLED.init(128, 64)` | `OLED.init(128, 64)` |
| show string "Hi" | `OLED.write_string_new_line("Hi")` | `OLED.writeStringNewLine("Hi")` |
| show number 5 | `OLED.write_num_new_line(5)` | `OLED.writeNumNewLine(5)` |
| clear OLED display | `OLED.clear()` | `OLED.clear()` |
| draw circle at x 64 y 32 radius 20 | `OLED.draw_circle(64, 32, 20)` | `OLED.drawCircle(64, 32, 20)` |
| draw rectangle | `OLED.draw_rectangle(10, 10, 50, 40)` | `OLED.drawRectangle(10, 10, 50, 40)` |

The screen is 128 dots across (x 0 to 127) and 64 down (y 0 to 63).

## Radio
| Block | Python | JavaScript |
|---|---|---|
| radio set group 7 | `radio.set_group(7)` | `radio.setGroup(7)` |
| radio send string "hi" | `radio.send_string("hi")` | `radio.sendString("hi")` |
| radio send number 3 | `radio.send_number(3)` | `radio.sendNumber(3)` |
| on radio received receivedString | `def on_received_string(receivedString):`<br>`    ...`<br>`radio.on_received_string(on_received_string)` | `radio.onReceivedString(function (receivedString) {`<br>`    ...`<br>`})` |

## Spot the difference
- **Python** uses `snake_case` names, a `:` at the end of lines that start a block, and **indenting** to show what's inside
- **JavaScript** uses `camelCase` names and `{ curly brackets }` to show what's inside. Indenting is just to make it easy for humans to read
- Both are case sensitive: `Button.A` works, `button.a` doesn't

---

# MicroPython (week 6, python.microbit.org)
Same ideas, different names. Always start with `from microbit import *`.

| What | MakeCode Python | MicroPython |
|---|---|---|
| scroll text | `basic.show_string("Hi")` | `display.scroll("Hi")` |
| show a number or icon | `basic.show_number(5)` / `basic.show_icon(IconNames.HEART)` | `display.show(5)` / `display.show(Image.HEART)` |
| clear screen | `basic.clear_screen()` | `display.clear()` |
| light one LED | `led.plot(2, 2)` | `display.set_pixel(2, 2, 9)` |
| wait | `basic.pause(1000)` | `sleep(1000)` |
| forever | `basic.forever(on_forever)` | `while True:` |
| button A | `input.on_button_pressed(Button.A, ...)` | `if button_a.was_pressed():` |
| shake | `input.on_gesture(Gesture.SHAKE, ...)` | `if accelerometer.was_gesture('shake'):` |
| random 1 to 6 | `randint(1, 6)` | `import random` then `random.randint(1, 6)` |
| temperature | `input.temperature()` | `temperature()` |
| light level | `input.light_level()` | `display.read_light_level()` |
| tune | `music.play_tone(262, 300)` | `import music` then `music.pitch(262, 300)` |
| pin on | `pins.digital_write_pin(DigitalPin.P0, 1)` | `pin0.write_digital(1)` |
| radio | `radio.set_group(7)`, `radio.send_string("hi")` | `import radio`, `radio.on()`, `radio.config(group=7)`, `radio.send("hi")`, `radio.receive()` |

**The OLED screen in MicroPython:** add Kitronik's `ssd1306.py` and `ssd1306_text.py` to your project, then `from ssd1306 import initialize, clear_oled`, `from ssd1306_text import add_text`, and `add_text(0, 0, "Hi")` (12 columns, 5 rows).

More: https://microbit-micropython.readthedocs.io/
