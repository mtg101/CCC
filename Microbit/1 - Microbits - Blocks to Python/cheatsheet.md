# micro:bit Cheat Sheet
Back to the [course page](students.md).

The same instructions as blocks and as MakeCode Python (Weeks 3 and 4), then MakeCode Python and MicroPython side by side (Weeks 5 and 6). If something here looks different from your editor, trust the editor!

Can't remember something? Drag the block into your code and see what it writes.

## Showing things
| Block | Python |
|---|---|
| show string "Hi" | `basic.show_string("Hi")` |
| show number 5 | `basic.show_number(5)` |
| show icon (heart) | `basic.show_icon(IconNames.HEART)` |
| show leds (draw a picture) | `basic.show_leds("""`<br>`    . # . # .`<br>`    ...`<br>`    """)` (5 rows: `#` on, `.` off) |
| clear screen | `basic.clear_screen()` |
| plot x 2 y 2 | `led.plot(2, 2)` |
| unplot x 2 y 2 | `led.unplot(2, 2)` |
| pause 1000 ms | `basic.pause(1000)` |

## Events (when something happens)
| Block | Python |
|---|---|
| on start | just write it at the top, no indent |
| forever | `def on_forever():`<br>`    ...`<br>`basic.forever(on_forever)` |
| on button A pressed | `def on_button_pressed_a():`<br>`    ...`<br>`input.on_button_pressed(Button.A, on_button_pressed_a)` |
| on shake | `def on_gesture_shake():`<br>`    ...`<br>`input.on_gesture(Gesture.SHAKE, on_gesture_shake)` |

## Sensors and maths
| Block | Python |
|---|---|
| pick random 1 to 6 | `randint(1, 6)` |
| temperature (°C) | `input.temperature()` |
| light level | `input.light_level()` |
| running time (ms) | `input.running_time()` |

## Variables, decisions and loops
| Block | Python |
|---|---|
| set score to 0 | `score = 0` |
| change score by 1 | `score += 1` |
| if ... else | `if score > 5:`<br>`    ...`<br>`else:`<br>`    ...` |
| else if | `elif score > 2:` |
| = (compare) | `==` (two equals asks "the same?"; one `=` puts in a box) |
| < (less than), ≥ (at least) | `score < 5`, `score >= 5` |
| and / or / not | `if food > 0 and fun > 0:`, `if a or b:`, `not asleep` |
| smaller / bigger of two | `min(a, b)` / `max(a, b)` |
| repeat 4 times | `for index in range(4):` |
| list | `notes = [262, 294, 330]` |
| for each value in list | `for note in notes:` |
| length of array | `len(notes)` |
| get value at 0 | `notes[0]` (the first one is number 0!) |
| add value to end | `notes.append(392)` |
| join "Hi " and name | `"Hi " + name` |
| divide, whole number only | `7 // 2` (gives 3) |

Changing a variable inside a Python `def`? Put `global score` as the first line inside it.

## Sound and pins
| Block | Python |
|---|---|
| play tone 262 Hz for 300 ms | `music.play_tone(262, 300)` |
| digital write pin P0 to 1 | `pins.digital_write_pin(DigitalPin.P0, 1)` |
| on pin P1 pressed (the fruit piano) | `def on_pin_pressed_p1():`<br>`    ...`<br>`input.on_pin_pressed(TouchPin.P1, on_pin_pressed_p1)` |
| on logo pressed | `def on_logo_pressed():`<br>`    ...`<br>`input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)` |

## Radio
| Block | Python |
|---|---|
| radio set group 7 | `radio.set_group(7)` |
| radio send string "hi" | `radio.send_string("hi")` |
| radio send number 3 | `radio.send_number(3)` |
| on radio received receivedString | `def on_received_string(receivedString):`<br>`    ...`<br>`radio.on_received_string(on_received_string)` |

## Python words
| Word | What it means | Like |
|---|---|---|
| `:` and indent | a line ending in `:` starts a block; the lines pushed in (4 spaces) under it are inside it | `if food == 0:` |
| variable | a box with a name, holding one thing | `food = 3` |
| string | words, in quotes | `"Biscuit"` |
| integer | a whole number | `3` |
| boolean | yes or no: `True` or `False` | `asleep = False` |
| `None` | nothing at all | `radio.receive()` when no message has come |
| list | lots of things in order, in `[ ]` | `answers = ["Yes", "No"]` |
| index | a thing's place in a list, counting from 0 | `answers[0]` |
| tuple | a few things kept together, in `( )` | a colour, `(40, 0, 0)` |
| function | instructions with a name, after `def`, run when you **call** it | `show_mood()` |
| parameter | a box a function is handed when it's called | `def check(button):` |
| `return` | hands an answer back, and leaves the function | `return "A"` |
| comment | a note after `#`: Python ignores it | `# red` |
| module | an extra part of Python you `import` | `import speech` |
| driver | code that knows how to talk to one kind of part, so your program doesn't have to (in MakeCode, an extension) | `import neopixel` |
| setting by name | a setting's name, `=`, its value, in the brackets | `radio.config(group=7)` |
| constant | a number set once, at the top, in CAPITALS | `NEAR = -46` |

## Spot the difference
- **Python** uses `snake_case` names, a `:` at the end of lines that start a block, and **indenting** to show what's inside
- Python is case sensitive: `Button.A` works, `button.a` doesn't

---

# MicroPython (Weeks 5 and 6, python.microbit.org)
Same ideas, different names. Always start with `from microbit import *`. And there are no events ("on button pressed"): your program is a `while True:` loop that keeps checking, with an `if` for each thing it reacts to. Week 5's [What's different from MakeCode](tutorials/w5_whats_different.md) shows the same program both ways.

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
| pick from a list | `answers[randint(0, len(answers) - 1)]` | `import random` then `random.choice(answers)` |
| number into words | `"It is " + str(5)` | `"It is " + str(5)` |
| your own picture | `basic.show_leds(...)` | `Image("09090:99999:99999:09990:00900")` (0 off to 9 brightest, `:` for the next row) |
| tilt | `input.acceleration(Dimension.X)` | `accelerometer.get_x()` |
| sound level | `input.sound_level()` | `microphone.sound_level()` |
| radio signal strength | `radio.received_packet(RadioPacketProperty.SIGNAL_STRENGTH)` | `radio.receive_full()` gives (message, strength, time) |
| see what your code is doing (debugging) | `serial.write_value("x", x)`, then **Show data** | `print("x is", x)`, then **Serial** / **Show serial** |
| keep a log of readings (V2) | (datalogger extension) | `import log`, `log.set_labels("temperature")`, `log.add({"temperature": temperature()})`, then open **MY_DATA** on the MICROBIT drive |
| talk | (can't!) | `import speech` then `speech.say("Hello")` |
| a tune as text | (one note at a time) | `music.play(["C4:4", "D4", "E4"])` or `music.play(music.NYAN)` |
| light strip, 30 lights | `strip = neopixel.create(DigitalPin.P1, 30, NeoPixelMode.RGB)` | `import neopixel` then `np = neopixel.NeoPixel(pin1, 30)` |
| one light red | `strip.set_pixel_color(0, neopixel.colors(NeoPixelColors.RED))`, `strip.show()` | `np[0] = (40, 0, 0)`, `np.show()` |

More: https://microbit-micropython.readthedocs.io/
