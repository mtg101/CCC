# micro:bits: Blocks to Python
## Week 4: Why Type? Blocks vs Python
Week 4 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-4](https://mtg101.github.io/CCC/mb-btp-4)** ([TV version](https://mtg101.github.io/CCC/mb-btp-4/tv))

How every class works, and how to ask for help: [the course page](students.md). Stuck on a name? The [cheat sheet](cheatsheet.md) has blocks and Python side by side.

Blocks and Python can do the same things in MakeCode. So why do programmers type? Today you find out for yourselves, **in pairs**: for each job below, **one of you does it in Blocks, the other in Python**, side by side. Then compare: which was easier? Which was quicker? Swap for the next job.

### Quick win: a magic 8-ball, two ways
Shake it, and it answers your question.
- **Blocks:** **set** `answers` **to** an **array of** words (in **Arrays**), then **on shake** → **show string** → **get value at** (**pick random** 0 to 19) from `answers`. Click the **+** to add each answer. Give it **20** answers.
- **Python:** type this, with 20 answers of your own:

```python
answers = ["Yes", "No", "Maybe", "Ask again", "Definitely", "No way",
           "Of course", "Never", "Probably", "I doubt it"]

def on_gesture_shake():
    basic.show_string(answers[randint(0, len(answers) - 1)])
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
```

Which one was easier to give 20 answers? Which one is easier to change an answer in?

### More jobs, two ways
Swap who does Blocks and who does Python each time.

| Job | In Blocks | In Python |
|---|---|---|
| **A 10-frame animation:** a stick person waving | 10 **show leds** blocks, clicking every dot | Copy one `basic.show_leds("""...""")`, paste it, and change a few `#`s and `.`s |
| **"Make everything twice as fast"** in a program with lots of **pause**s | Find and click every pause block | **Ctrl+H** (find and replace): replace `500` with `250` |
| **A combo score:** each hit in a row is worth more | Three maths blocks, one inside another | `score = score + 10 * streak` |
| **Give your code to a friend** to type in at home | Describe every block, or draw them | Write it on paper, or paste it in a message |
| **See your whole program on this small screen:** open the biggest thing you've made | Scroll round a sprawl of blocks | How many lines fit on the screen? |

### Then: loops and lists
Python really wins when you do the same thing lots of times. Type this:

```python
for x in range(5):
    led.plot(x, 2)
    basic.pause(200)
```

Flip to Blocks to see it. Now a tune as a list of notes (262 is middle C):

```python
notes = [262, 294, 330, 349, 392, 440, 494, 523]

def on_button_pressed_a():
    for note in notes:
        music.play_tone(note, 300)
input.on_button_pressed(Button.A, on_button_pressed_a)
```

**Change it:** write your own tune by changing the numbers. Light up **every** LED with a loop inside a loop. Make a list of icons and loop through it for an animation.

### Talk about it
When would you still use Blocks? (There are good answers! Blocks are great for starting out, and for seeing the shape of a program.) When would you rather type?

### Download it to your micro:bit
Try your code in the simulator first, then:
1. Plug your micro:bit into the laptop with the USB cable.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is on the real micro:bit!
4. Plug in the battery pack, unplug the cable, and take it for a walk.
5. Changed your code? Download it again.

### Before you go
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, or copy the **link** onto paper. It opens in MakeCode at home, no account needed. More: [Keeping your projects](../saving.md).
- **Want your own micro:bit?** Get a **micro:bit V2 Go** kit: the micro:bit with a USB cable and a battery pack, about **£18 plus postage**, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack). Everything we do in class also works in the simulator at home, for free.

---

[← Week 3](week_3.md) · [All weeks](students.md) · [Week 5 →](week_5.md)
