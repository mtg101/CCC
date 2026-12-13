# micro:bits: Blocks to Python
## Week 5: Real Python
Week 5 of 6. No blocks today! The micro:bit Python editor: https://python.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-5](https://mtg101.github.io/CCC/mb-btp-5)** ([TV version](https://mtg101.github.io/CCC/mb-btp-5/tv))

How every class works, and how to ask for help: [the course page](students.md). Stuck on a name? The [cheat sheet](cheatsheet.md#micropython-weeks-5-and-6-pythonmicrobitorg) has MakeCode and MicroPython side by side.

Today you use **MicroPython**, the Python that programmers use on the micro:bit, in its own editor. There are no blocks to flip back to, and it can do things MakeCode can't: like **talk**. Into music? Skip to [your own techno track](#then-make-your-own-techno-track) whenever you like.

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
- Names are different: `display.show` instead of `basic.show_number`, and `sleep` instead of `basic.pause`. Every library names things its own way, and programmers look things up all the time: use the [cheat sheet](cheatsheet.md#micropython-weeks-5-and-6-pythonmicrobitorg) or the editor's **Reference** tab.

### Main build: a talking magic 8-ball
Your Week 4 magic 8-ball, but it says the answer out loud. `random.choice` picks one thing from a list:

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

### Then: the light strip, in Python
There's one strip between two today: share it with the person next to you, and take turns. Clip it on the same way as in Week 2: **pin 0** to **yellow**, **3V** to **red**, **GND** to **black**. In MicroPython, each light is a list item holding (red, green, blue). **Keep the numbers at 40 or less**: that's bright enough, and safe for the micro:bit's power.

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
- **Change it:** write a function `chase(colour)` that lights one light at a time along the strip. Or `twinkle()`, that lights a random light (`random.randint(0, 7)`, with `import random` at the top).
- **Challenge:** button A and B change between your patterns. Keep whole-strip flashes slower than 3 a second (a `sleep` of 300 or more).
- **Sound and lights together?** Sound comes out of pin 0 as well as the speaker, which upsets the strip. Add `pin=None` to keep sound on the speaker only: `music.play(music.NYAN, pin=None)`.

### Then: make your own techno track
Remember the music from Week 3? That was **Techno:bit**: one micro:bit playing drums, bass and a tune all at once. Now **you** make the music, on a web page, and play it on your micro:bit. There's no wrong answer: only what sounds good to you.
1. Open the **Techno:bit tracker: [mtg101.github.io/Techno-bit/tracker](https://mtg101.github.io/Techno-bit/tracker/)**. It opens with a tune: press **▶ Song** to hear it. **Examples** at the top has more songs to play and take apart. **Want to make your own?** Press **▶ Show me** (top left) and watch it make a little song in front of you, key by key (your song comes back afterwards). Then press **New** to start your own. Time runs down the page, and there are 4 tracks side by side: each can play any instrument.
2. Pick an instrument on the right, click a square, and type a note: the bottom row of letters (**Z X C V**...) plays like a piano. **Start with the drums:** a kick every 4 rows and a snare in between. Then add a bass line, then a tune on top. Press **▶ Song** to hear it.
3. **Put it on your micro:bit:** plug it in and press **Send to micro:bit**. The first time, a box pops up: pick your micro:bit and press **Connect**. It plays straight away (**B** stops it). Unplug it, battery pack on: your micro:bit plays your track!
   **Send to micro:bit** doesn't work? Press **Download .hex** and drag the file onto the **MICROBIT** drive.
4. **Take your song home:** press **Share…** at the top, and your song turns into a QR code. Scan it with a phone (yours, or your family's at pickup) and tap the link: the phone plays your song, and **Send this link to your computer** sends it on, by email or a message. At home, the link opens your song in the tracker, ready to play and change. Keep the link safe: your whole song is inside it, and it's the only copy.
- **Change it:** make it faster or slower, try a different instrument, add a second part that plays after the first.
- **With a friend:** take turns on one laptop: one of you makes the drums and bass, the other adds the tune on top.
- **Curious how it works?** Your song is saved as text (**Save song.py** shows you), the page packs it small, and a Python program on the micro:bit reads it and turns it into sound. Ask a helper to show you.

### Challenges: more Python
Done the 8-ball, the singing and the strip, and want more code? These get harder as you go down. Each starts from a few lines: the rest is up to you. (The [cheat sheet](cheatsheet.md#micropython-weeks-5-and-6-pythonmicrobitorg) and the **Reference** tab have the names.)

1. **A talking thermometer:** press A, and it says the temperature out loud. Speech needs words, so turn the number into words with `str()`:

   ```python
   if button_a.was_pressed():
       speech.say("It is " + str(temperature()) + " degrees")
   ```

   Put it inside a `while True:` loop (with `sleep(100)` at the end). Then make it say "brr" if it's below 18.

2. **Your own pictures, with brightness:** in MicroPython you can draw a picture with numbers: 0 is off, 9 is full brightness, and `:` starts the next row.

   ```python
   ghost = Image("09990:90909:99999:99999:90909")
   display.show(ghost)
   ```

   Draw two or three pictures, put them in a list, and play them as an animation: `display.show([ghost, ghost2], delay=300, loop=True)`. Try a fading one, with 9s, 5s and 1s.

3. **A tilt theremin:** a strange instrument you play by tilting. `accelerometer.get_x()` is a number from about -1000 (tilted left) to 1000 (tilted right):

   ```python
   import music
   while True:
       music.pitch(600 + accelerometer.get_x() // 4, 50)
   ```

   **What's `//`?** Dividing, but keeping only the whole number: `7 // 2` is 3, not 3.5. So the tilt (-1000 to 1000) becomes -250 to 250, and the pitch goes from 350 (low) to 850 (high). Change the 4 to 2 for a wider range.

   Make tilting forward and back (`get_y()`) change something too. Button B for silence (`music.stop()`)?

4. **A counting robot:** a variable `count` that goes up each time you press A. Press B, and it says "You pressed it 7 times" (with the real number). Then: it gets bored, and says "Stop it!" after 10.

5. **A maths quiz that talks:** pick two random numbers from 2 to 12 (`random.randint(2, 12)`), and say the question: "What is 7 times 8?". Then show the answer on the screen after 5 seconds. Keep score?

6. **A sound meter on the strip:** `microphone.sound_level()` is a number from 0 (silent) to 255 (very loud). Write a function that turns it into how many lights to light:

   ```python
   def how_many(level):
       return level // 32
   ```

   `return` hands an answer back: `how_many(100)` gives 3. Light that many lights in green, the rest off, in a `while True:`. Sing, clap and whisper at it. (Numbers at 40 or less!)

7. **A talking story where you choose:** the micro:bit tells a story, and at each turn says "Press A to open the door, or B to run away". Make at least three choices before the end. Can your neighbour reach the treasure? This function waits for a button, and hands back which one: use it at every choice.

   ```python
   def choose():
       while True:
           if button_a.was_pressed():
               return "A"
           if button_b.was_pressed():
               return "B"
           sleep(50)

   speech.say("You find a door. Press A to open it, or B to run away.")
   if choose() == "A":
       speech.say("It creaks open...")
   else:
       speech.say("You run into a forest...")
   ```

### Send it to your micro:bit
Try your code in the editor's simulator first, then:
1. Plug your micro:bit into the laptop with the USB cable.
2. Click **Send to micro:bit**. The first time, follow the steps and pick your micro:bit from the list (like [connecting in MakeCode](../connecting.md)). It's slow the first time, because it puts MicroPython onto your micro:bit.
3. Watch the light on the back flash. Now your Python is on the real micro:bit!
4. Plug in the battery pack, unplug the cable, and try it.
5. Changed your code? Send it again.

**Send to micro:bit** doesn't work? Click **Save** instead, and drag the file it downloads onto the **MICROBIT** drive.

### Before you go
- Leave your best program running on your micro:bit, and show your family what you made when they pick you up!
- Unclip the strip and put it and the clips back where a helper says.
- python.microbit.org has no share links. Everything on this page is here to type in again at home: copy **your own changes** onto paper before you go. More: [Keeping your projects](../saving.md).
- **Want your own micro:bit?** Get a **micro:bit V2 Go** kit: the micro:bit with a USB cable and a battery pack, about **£18 plus postage**, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack). Everything we do in class also works in the simulator at home, for free.

---

[← Week 4](week_4.md) · [All weeks](students.md) · [Week 6 →](week_6.md)
