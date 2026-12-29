# Week 4 · micro:bits: Blocks to Python
## Finished code: Secret Codes: Why Spies Type
> **Only for a class you missed, or to play with at home.** In class, don't copy and paste: you learn by typing the code and fixing it. Stuck? Ask an assistant.

Every program from Week 4's tutorials, finished, ready to copy and paste. (Not the challenges: they're yours to work out.)

**How to use it:**
1. Start a **New Project** in MakeCode: https://makecode.microbit.org/
2. Switch to **Python** at the top (the switch says Blocks and JavaScript or Python).
3. Click in the code, select it all (**Ctrl+A**) and paste over it (**Ctrl+V**).
4. Try it in the simulator, then [download it](../../connecting.md). Flip back to **Blocks** to see the blocks it makes.

### Part 1: what's a list?
From: [Week 4's page](../week_4.md)

```python
codebook = ["Yes", "No", "Run!"]
basic.show_string(codebook[1])
```

### A codebook, two ways (the Python one)
From: [its tutorial](w4_codebook.md)

```python
codebook = ["Yes", "No", "Meet at the gate", "Watch the gate",
            "Hide it by the gate", "Run!"]
code = 0
radio.set_group(1)

def on_button_pressed_a():
    global code
    code += 1
    if code >= len(codebook):
        code = 0
    basic.show_number(code)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    radio.send_number(code)
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_received_number(receivedNumber):
    basic.show_string(codebook[receivedNumber])
radio.on_received_number(on_received_number)
```

### A whole message
From: [its tutorial](w4_secret_message.md)

```python
codebook = ["Yes", "No", "Meet at the library", "Watch the library",
            "Hide it by the library", "Run!", "All clear", "Help!",
            "Tonight", "Trust nobody"]
message = [2, 8, 9]
code = 0
radio.set_group(1)

def on_button_pressed_a():
    global code
    code += 1
    if code >= len(codebook):
        code = 0
    basic.show_number(code)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    radio.send_number(code)
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_received_number(receivedNumber):
    basic.show_string(codebook[receivedNumber])
radio.on_received_number(on_received_number)

def on_button_pressed_ab():
    for secret in message:
        radio.send_number(secret)
        basic.pause(200)
input.on_button_pressed(Button.AB, on_button_pressed_ab)
```

### Spy radio: the double cipher
From: [its tutorial](w4_spy_radio.md)

```python
codebook = ["Meet at the park", "Meet at the shops", "At noon",
            "Tomorrow", "Bring a friend",
            "Meet at the library", "Meet at the gate", "At midnight",
            "Tonight", "Come alone"]
message = [5, 8, 9]
KEY = 3
code = 0
radio.set_group(1)

def on_button_pressed_a():
    global code
    code += 1
    if code >= len(codebook):
        code = 0
    basic.show_number(code)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    radio.send_number(code + KEY)
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_button_pressed_ab():
    for secret in message:
        radio.send_number(secret + KEY)
        basic.pause(200)
input.on_button_pressed(Button.AB, on_button_pressed_ab)

def on_received_number(receivedNumber):
    basic.show_string(codebook[receivedNumber - KEY])
radio.on_received_number(on_received_number)
```

### Spy radio: the listeners' micro:bit
From: [its tutorial](w4_spy_radio.md)

```python
radio.set_group(1)

def on_received_number(receivedNumber):
    basic.show_number(receivedNumber)
radio.on_received_number(on_received_number)
```

### Caesar's own cipher, with letters
From: [its tutorial](w4_caesar.md)

```python
alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
KEY = 3
radio.set_group(1)

def shift(text: str, key: number):
    result = ""
    for letter in text:
        place = alphabet.index_of(letter)
        if place < 0:
            result += letter
        else:
            result += alphabet.char_at((place + key) % 26)
    return result

def on_button_pressed_a():
    radio.send_string(shift("MEET AT THE RIVER", KEY))
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_received_string(receivedString):
    basic.show_string(shift(receivedString, 26 - KEY))
radio.on_received_string(on_received_string)
```

### A magic 8-ball
From: [its tutorial](w4_magic_8ball.md)

```python
answers = ["Yes", "No", "Maybe", "Ask again", "Definitely",
           "No way"]

def on_gesture_shake():
    basic.show_string(answers[randint(0, len(answers) - 1)])
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

### Two races: everything twice as fast
From: [its tutorial](w4_two_races.md)

```python
def on_button_pressed_a():
    basic.show_icon(IconNames.HEART)
    basic.pause(500)
    basic.show_icon(IconNames.SMALL_HEART)
    basic.pause(500)
    basic.show_icon(IconNames.HAPPY)
    basic.pause(500)
    basic.show_icon(IconNames.SURPRISED)
    basic.pause(500)
    basic.show_icon(IconNames.DIAMOND)
    basic.pause(500)
    basic.show_icon(IconNames.SMALL_DIAMOND)
    basic.pause(500)
    basic.show_icon(IconNames.HEART)
    basic.pause(500)
    basic.clear_screen()
input.on_button_pressed(Button.A, on_button_pressed_a)
```

### Two races: the 7 times table
From: [its tutorial](w4_two_races.md)

```python
def on_button_pressed_a():
    for n in range(1, 13):
        basic.show_number(7 * n)
input.on_button_pressed(Button.A, on_button_pressed_a)
```

### Loops and lists: a loop
From: [its tutorial](w4_loops_and_lists.md)

```python
for x in range(5):
    led.plot(x, 2)
    basic.pause(200)
```

### Loops and lists: a tune from a list
From: [its tutorial](w4_loops_and_lists.md)

```python
notes = [262, 294, 330, 349, 392, 440, 494, 523]

def on_button_pressed_a():
    for note in notes:
        music.play_tone(note, 300)
input.on_button_pressed(Button.A, on_button_pressed_a)
```

### Loops and lists: a loop inside a loop
From: [its tutorial](w4_loops_and_lists.md)

```python
for y in range(5):
    for x in range(5):
        led.plot(x, y)
```

### Loops and lists: a list of pictures
From: [its tutorial](w4_loops_and_lists.md)

```python
pictures = [IconNames.HEART, IconNames.HAPPY, IconNames.DUCK]
def on_forever():
    for picture in pictures:
        basic.show_icon(picture)
basic.forever(on_forever)
```

### Your turn: a list of names (one answer: yours can be different)
From: [its tutorial](w4_loops_and_lists.md)

```python
names = ["Ada", "Sam", "Priya"]

def on_button_pressed_b():
    for name in names:
        basic.show_string(name)
input.on_button_pressed(Button.B, on_button_pressed_b)
```

### Copy me: a memory game (all four steps)
From: [its tutorial](w4_copy_me.md)

```python
sequence = [randint(0, 1)]

def show_sequence():
    for move in sequence:
        if move == 0:
            basic.show_arrow(ArrowNames.WEST)
        else:
            basic.show_arrow(ArrowNames.EAST)
        basic.pause(300)
        basic.clear_screen()
        basic.pause(200)

show_sequence()

position = 0

def new_round():
    global position
    sequence.append(randint(0, 1))
    position = 0
    show_sequence()

def check(button):
    global position, sequence
    if button == sequence[position]:
        position += 1
        if position == len(sequence):
            basic.show_icon(IconNames.YES)
            basic.pause(500)
            basic.clear_screen()
            new_round()
    else:
        basic.show_icon(IconNames.NO)
        basic.pause(500)
        basic.show_number(len(sequence) - 1)
        sequence = [randint(0, 1)]
        position = 0
        basic.pause(1000)
        show_sequence()

def on_button_pressed_a():
    check(0)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    check(1)
input.on_button_pressed(Button.B, on_button_pressed_b)
```

### More jobs: a waving stick person
From: [its tutorial](w4_more_jobs.md)

```python
def on_forever():
    basic.show_leds("""
        . . # . .
        . # # # .
        # . # . #
        . # . # .
        # . . . #
        """)
    basic.show_leds("""
        . . # . .
        # # # # #
        . . # . .
        . # . # .
        # . . . #
        """)
    basic.show_leds("""
        # . # . .
        . # # # #
        . . # . .
        . # . # .
        # . . . #
        """)
    basic.show_leds("""
        # . # . #
        . # # # .
        . . # . .
        . # . # .
        # . . . #
        """)
    basic.show_leds("""
        . . # . #
        # # # # .
        . . # . .
        . # . # .
        # . . . #
        """)
    basic.show_leds("""
        . . # . #
        . # # # .
        # . # . .
        . # . # .
        # . . . #
        """)
basic.forever(on_forever)
```

### More jobs: a combo score
From: [its tutorial](w4_more_jobs.md)

```python
score = 0
streak = 0

def on_button_pressed_a():
    global score
    global streak
    streak = streak + 1
    score = score + 10 * streak
    basic.show_number(score)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global streak
    streak = 0
    basic.show_icon(IconNames.NO)
input.on_button_pressed(Button.B, on_button_pressed_b)
```

### More jobs: sparkles
From: [its tutorial](w4_more_jobs.md)

```python
def on_gesture_shake():
    for i in range(100):
        led.toggle(randint(0, 4), randint(0, 4))
        basic.pause(20)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

---

Back to [Week 4's page](../week_4.md).
