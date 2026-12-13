# micro:bits: Blocks to Python
## Week 6: Real Python
Week 6 of 6. No blocks today! The micro:bit Python editor: https://python.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-6](https://mtg101.github.io/CCC/mb-btp-6)** ([TV version](https://mtg101.github.io/CCC/mb-btp-6/tv))

How every class works, and how to ask for help: [the course page](students.md). Stuck on a name? The [cheat sheet](cheatsheet.md#micropython-week-6-pythonmicrobitorg) has MakeCode and MicroPython side by side.

Today you use **MicroPython**, the Python that programmers use on the micro:bit, in its own editor. There are no blocks to flip back to, and it can do things MakeCode can't: like **talk**.

### Quick win: make it talk
Open https://python.microbit.org/, delete what's there, and type:

```python
from microbit import *
import speech

speech.say("Hello! I am a micro:bit")
```

Try it in the simulator, then send it to your micro:bit (see the bottom of this page). Make it say your name. Make it say something silly.

### What's different here
- `from microbit import *` and `import speech`: here you ask for things before you use them.
- No **on start** or **forever**: the program just runs from the top. For "forever", you write `while True:`.
- Names are different: `display.show` instead of `basic.show_number`, and `sleep` instead of `basic.pause`. Every library names things its own way, and programmers look things up all the time: use the [cheat sheet](cheatsheet.md#micropython-week-6-pythonmicrobitorg) or the editor's **Reference** tab.

### Main build: a talking magic 8-ball
Your Week 5 magic 8-ball, but it says the answer out loud. `random.choice` picks one thing from a list:

```python
from microbit import *
import speech
import random

answers = ["Yes", "No", "Maybe", "Ask me later", "Definitely",
           "No way", "Of course", "I don't think so"]

while True:
    if accelerometer.was_gesture('shake'):
        display.show(Image.SURPRISED)
        speech.say(random.choice(answers))
        display.clear()
    sleep(100)
```

- **Change it:** your own answers (20 of them!). A different face for thinking. Make it say "Ask me a question" when you press A.

### Then: make it sing
Tunes are text in MicroPython: a list of notes, `"C4:4"` is the note C, held for 4 beats.

```python
from microbit import *
import music

music.play(music.NYAN)
music.play(["C4:4", "D4", "E4", "C4", "C4", "D4", "E4", "C4"])
```

- **Change it:** write a tune you know as a list. Try `music.BIRTHDAY`, `music.ENTERTAINER` and the others in the **Reference** tab.
- **Challenge:** it can sing words too: `speech.sing("#115DOWWWW")`. The number after the `#` is the pitch (smaller is higher).

### Then: make your own techno track
Remember the music from Week 4? That was **Techno:bit**: one micro:bit playing drums, bass and a tune all at once. Now **you** make the music, on a web page, and play it on your micro:bit. There's no wrong answer: only what sounds good to you.
1. Open the **Techno:bit tracker: [mtg101.github.io/Techno-bit/tracker](https://mtg101.github.io/Techno-bit/tracker/)**. It opens with a tune: press **▶ Song** to hear it. **Examples** at the top has more songs to play and take apart. **Want to make your own?** Press **▶ Show me** (top left) and watch it make a little song in front of you, key by key (your song comes back afterwards). Then press **New** to start your own. Time runs down the page, and there are 4 tracks side by side: each can play any instrument.
2. Pick an instrument on the right, click a square, and type a note: the bottom row of letters (**Z X C V**...) plays like a piano. **Start with the drums:** a kick every 4 rows and a snare in between. Then add a bass line, then a tune on top. Press **▶ Song** to hear it.
3. **Put it on your micro:bit:** plug it in and press **Send to micro:bit**. The first time, a box pops up: pick your micro:bit and press **Connect**. It plays straight away (**B** stops it). Unplug it, battery pack on: your micro:bit plays your track!
   **Send to micro:bit** doesn't work? Press **Download .hex** and drag the file onto the **MICROBIT** drive.
- **Change it:** make it faster or slower, try a different instrument, add a second part that plays after the first.
- **With your partner:** share one laptop and take turns: one of you makes the drums and bass, the other adds the tune on top.
- **Curious how it works?** Your song is saved as text (**Save song.py** shows you), the page packs it small, and a Python program on the micro:bit reads it and turns it into sound. Ask a helper to show you.

### Then: the light strips, in Python (with your partner)
Clip your Week 3 light strip back on, the same way: **pin 0** to **yellow**, **3V** to **red**, **GND** to **black**. In MicroPython, each light is a list item holding (red, green, blue). **Keep the numbers at 40 or less**: that's bright enough, and safe for the micro:bit's power.

```python
from microbit import *
import neopixel

np = neopixel.NeoPixel(pin0, 8)

def fill(colour):
    for i in range(len(np)):
        np[i] = colour
    np.show()

while True:
    fill((40, 0, 0))   # red
    sleep(500)
    fill((0, 0, 40))   # blue
    sleep(500)
```

`fill` is **your own function**: you made up its name and what it does, and now you can use it as many times as you like.
- **Change it:** write a function `chase(colour)` that lights one light at a time along the strip. Or `twinkle()`, that lights a random light (`random.randint(0, 7)`).
- **Challenge:** button A and B change between your patterns. Keep whole-strip flashes slower than 3 a second (a `sleep` of 300 or more).
- **Sound and lights together?** Sound comes out of pin 0 as well as the speaker, which upsets the strip. Add `pin=None` to keep sound on the speaker only: `music.play(music.NYAN, pin=None)`.

### Then: radio, in Python (with your partner)
Your Week 3 radio, rewritten:

```python
from microbit import *
import radio

radio.on()
radio.config(group=7)   # pick your own number, 0 to 255

while True:
    if button_a.was_pressed():
        radio.send("hi")
    message = radio.receive()
    if message:
        display.scroll(message)
    sleep(50)
```

- **Change it:** button B sends a different word. A message makes your partner's micro:bit talk, or changes the colour of their lights.

### The same Python runs everywhere
The Python you've learned (variables, `if`, `while`, `for` loops, lists, `random.choice`, your own functions) works the same on a laptop, a Raspberry Pi, a website or a games server. Only the micro:bit bits (`display`, `button_a`, `speech`) are special. Want more Python? Ask a helper which club course is next.

Leave your best program running on your micro:bit, and show your family what you made when they pick you up!

### Send it to your micro:bit
Try your code in the editor's simulator first, then:
1. Plug your micro:bit into the laptop with the USB cable.
2. Click **Send to micro:bit**. The first time, follow the steps and pick your micro:bit from the list (like [connecting in MakeCode](../connecting.md)). It's slow the first time, because it puts MicroPython onto your micro:bit.
3. Watch the light on the back flash. Now your Python is on the real micro:bit!
4. Plug in the battery pack, unplug the cable, and try it.
5. Changed your code? Send it again.

**Send to micro:bit** doesn't work? Click **Save** instead, and drag the file it downloads onto the **MICROBIT** drive.

### Before you go
- python.microbit.org has no share links. Everything on this page is here to type in again at home: copy **your own changes** onto paper before you go. More: [Keeping your projects](../saving.md).
- **Want your own micro:bit?** Get a **micro:bit V2 Go** kit: the micro:bit with a USB cable and a battery pack, about **£18 plus postage**, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack). Everything we do in class also works in the simulator at home, for free.

---

[← Week 5](week_5.md) · [All weeks](students.md)
