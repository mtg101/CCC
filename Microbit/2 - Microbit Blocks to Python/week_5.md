# micro:bit Blocks to Python
## Week 5: Talking micro:bits
Week 5 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb2-5](https://mtg101.github.io/CCC/mb2-5)** ([TV version](https://mtg101.github.io/CCC/mb2-5/tv))

How every class works, how to flip between Blocks and Python, and how to ask for help: [the course page](students.md). Stuck on a name? The [cheat sheet](cheatsheet.md) has blocks, Python and JavaScript side by side.

Find a partner, and pick a radio group number (1 to 255) that no one else is using. Write it on the board so nobody clashes.

### Quick win: a two-way messenger, in Python
You both type this, with your own group number instead of 7:

```python
radio.set_group(7)

def on_button_pressed_a():
    radio.send_string("hi")
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_received_string(receivedString):
    basic.show_string(receivedString)
radio.on_received_string(on_received_string)
```

The simulator shows **two** micro:bits once you use radio, so you can test it straight away. Then download it to both real micro:bits.

### Make your own command
`on_received_string(receivedString)` is *given* something: the message. That's the bit in brackets. Write your own:

```python
def show_and_beep(message):
    basic.show_string(message)
    music.play_tone(880, 100)
```

Then use `show_and_beep(receivedString)` instead of `basic.show_string(receivedString)`.

### Change it
- Make button B send a different message
- Send a number with `radio.send_number`, and receive it with `radio.on_received_number`. Make a remote-control dice!
- Show an icon instead of scrolling text

### Challenge
- Rock, paper, scissors: shake to pick a random 0, 1 or 2, send it, and show what *they* picked. Who won?
- Hot potato: a number goes back and forth, 1 less each time. Whoever's holding it at 0 loses!

### Download it to your micro:bit
Try your code in the simulator first, then:
1. Plug your micro:bit into the laptop with the USB cable.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is on the real micro:bit!
4. Plug in the battery pack, unplug the cable, and take it for a walk.
5. Changed your code? Download it again.

---

[← Week 4](week_4.md) · [All weeks](students.md) · [Week 6 →](week_6.md)
