# micro:bits: Blocks to Python
## Week 5: Real Python
Week 5 of 6. No blocks today! The micro:bit Python editor: https://python.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-5](https://mtg101.github.io/CCC/mb-btp-5)** ([TV version](https://mtg101.github.io/CCC/mb-btp-5/tv))

How every class works, and how to ask for help: [the course page](students.md). Stuck on a name? The [cheat sheet](cheatsheet.md#micropython-weeks-5-and-6-pythonmicrobitorg) has MakeCode and MicroPython side by side.

**Asking for help?** Say what you're trying to do and what happens instead, like "the micro:bit scrolls an error about line 7, but line 7 looks right to me", not just "it's broken".

Today you use **MicroPython**, the Python that programmers use on the micro:bit, in its own editor. There are no blocks to flip back to, and it can do things MakeCode can't: like **talk**. Into music? Skip to [your own techno track](#then-make-your-own-techno-track) whenever you like.

### Quick win: make it talk
Open https://python.microbit.org/, delete what's there, and type:

```python
from microbit import *
import speech

speech.say("Hello! I am a micro:bit")
```

Try it in the simulator, then send it to your micro:bit (see the bottom of this page). Make it say your name. Make it say something silly.

### Finding your way round the editor
No blocks, but plenty of help. Have a look round:

![The python.microbit.org editor, with its parts numbered: 1 Reference and 2 API on the left, 3 your code in the middle, 4 the simulator and its ▶ button top right, 5 the sensors under it, and 6 the Send to micro:bit button at the bottom](images/week_5/editor.png)

- **On the left: Reference.** Everything the micro:bit can do, in groups (display, buttons, sound, radio...), each with a little example. **Drag an example into your code**, or copy it, then change it. **Ideas**, next to it, has whole projects to try.

  ![The Reference tab open on the left: Variables, Display, Buttons, Loops, Logic, Accelerometer, each with a picture and a little example](images/week_5/reference.png)

- **Also on the left: API.** The full list of everything in MicroPython for the micro:bit, a part (programmers say a **module**) at a time: `display`, `music`, `speech`, `radio`, `log` and more, with what each thing does. It's where the hidden extras live: dozens of built-in pictures (try `Image.GIRAFFE`), sound effects, tunes, and ways to make speech sound different. **Explore it:** find three things you didn't know the micro:bit could do, and try one.
- **On the right: the simulator.** A pretend micro:bit that runs your code: press **▶** to start it. Under it are the **sensors**: sliders for temperature, light and sound, and buttons to shake or tilt it. So you can test a thermometer without a heater!
- **The dot popup:** type `display.` (with the dot) and a list pops up of everything `display` can do, just like MakeCode in Week 3. The arrow keys and **Enter** pick from it. Type the `(` and it tells you what goes in the brackets. Hover over any name to see what it does.

  ![Typing display. makes a list pop up of everything display can do](images/week_5/dot_popup.gif)

- **Red squiggles** mean a bug, just like in Week 3: hover over it to read what's wrong.

### What's different here
- `from microbit import *` and `import speech`: here you ask for things before you use them.
- No **on start** or **forever**: the program just runs from the top. For "forever", you write `while True:`.
- Names are different: `display.show` instead of `basic.show_number`, and `sleep` instead of `basic.pause`. Every library names things its own way, and programmers look things up all the time: use the [cheat sheet](cheatsheet.md#micropython-weeks-5-and-6-pythonmicrobitorg) or the editor's **Reference** tab.

### Things only real Python can do
MakeCode can't do any of these. Each is a line or two: try them in a new file, one at a time (keep `from microbit import *` at the top).

- **Ready-made animations:** a clock hand going round, then a spinning arrow.

  ```python
  display.show(Image.ALL_CLOCKS, loop=True, delay=100)
  ```

  Change it to `Image.ALL_ARROWS`. Make it spin faster.

- **Pictures with brightness:** in MakeCode each light is on or off. Here it's **0** (off) to **9** (full brightness), one number per light, five per row, with `:` between the rows:

  ```python
  ghost = Image("09990:90909:99999:99999:90909")
  display.show(ghost)
  ```

  Draw your own. Make one that fades, with 9s, 5s and 1s. Then put two pictures in a list and animate them: `display.show([ghost, ghost2], delay=300, loop=True)`.

- **Enormous numbers:** `**` means "to the power of", so `2 ** 100` is 2 times itself 100 times.

  ```python
  display.scroll(2 ** 100)
  ```

  Count the digits as they go past! MakeCode gets numbers this big wrong. Try `9 ** 50`.

- **Word tricks:** `[::-1]` turns words backwards, and `.upper()` makes them SHOUT.

  ```python
  import speech
  word = "hello"
  display.scroll(word[::-1])
  speech.say(word.upper())
  ```

  Make it say your name backwards. What does `"racecar"[::-1]` give?

- **Stretch: a dictionary.** A list you look things up in by name, not by number. MakeCode's Python can't do these:

  ```python
  import speech
  sounds = {"cat": "meow", "dog": "woof", "cow": "moo"}
  speech.say(sounds["dog"])
  ```

  Add more animals. Then: button A says a random one (`import random`; `name = random.choice(list(sounds))` picks an animal, then say `sounds[name]`).

### Then: a talking magic 8-ball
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

### Then: when it goes wrong
In Blocks, lots of mistakes were impossible: a block only clicks in where it fits. Typing gives you many more ways to get it wrong, and that's normal. Real programmers spend a big part of their time **debugging**: finding out why the code doesn't do what they meant. There are two kinds of bug:
- **It stops with an error.** Python can't run a line: a typo, a missing bracket, a name it doesn't know.
- **It runs, but does the wrong thing.** No error at all, so Python can't help you. You have to find out what the code is *really* doing.

#### Errors: read the line number
When a running program hits an error, the micro:bit **scrolls a message across its lights**, like `line 12 NameError`. The message can be confusing, but the **line number** tells you where to look: the editor numbers every line down the left. Check that line, and the one above it.

**Try it:** in your 8-ball, misspell `answers` as `anwsers` on the `random.choice` line. Send it, shake it, and watch. Which line does it say? (`NameError` means "I don't know that name".) Fix it.

#### Wrong answers: make it tell you, with `print`
Last week, MakeCode's **debugger** let you run your code one line at a time and watch the variables. This editor doesn't have one: you can't pause a program running on a real micro:bit. So programmers use the oldest trick there is, and it works on every computer: make the program **tell you what it's doing**.

`print` sends a line of text from the micro:bit back to the laptop (not to the lights). The text arrives in a panel called **serial**: think of it as a message channel along the USB cable.

1. In your 8-ball, swap the line `speech.say(random.choice(answers))` for these three (pushed in the same amount):

   ```python
           answer = random.choice(answers)
           print("Shaken! Picked:", answer)
           speech.say(answer)
   ```

   Now the answer goes into a variable first, so you can both `print` it and say it.
2. **In the simulator:** press **▶**, click **Show serial** under the micro:bit, then press the **▷** next to **shake** a few times. Each shake writes a line, like `Shaken! Picked: Maybe`.

   ![The serial panel under the simulator, after four shakes: four lines, each Shaken! Picked: and an answer](images/week_5/serial.png)

3. **On a real micro:bit:** send it, keep the cable plugged in, and click **Show serial**. Shake it, and watch the lines arrive.

**How to use it to find a bug:** pick the variable you're unsure about, `print` it just before the line that goes wrong, and run it. Is the number or word what you expected? If not, the bug is earlier: move your `print` up, and try again. Once it's fixed, take the `print` lines out (or leave them: they don't show on the lights).

#### Then: log some data, like a scientist
`print` only works while the cable is plugged in. A micro:bit V2 can also keep a **log**: a table of readings it writes down on its own, on battery, with no laptop. Scientists do this with weather stations and space probes. This one writes down the temperature and the light level every 10 seconds:

```python
from microbit import *
import log

log.set_labels("temperature", "light", timestamp=log.SECONDS)

while True:
    log.add({"temperature": temperature(), "light": display.read_light_level()})
    display.show(Image.YES)
    sleep(10000)
```

- `set_labels` names the columns of your table. `timestamp=log.SECONDS` adds a column for when each reading was taken.
- `log.add` adds one row to the table: each label, and the reading that goes with it.

Send it, put the battery pack on, unplug it, and leave it somewhere: by the window, in the corridor, under a coat. Come back in 10 minutes and plug it in. On the laptop, open the **MICROBIT** drive (like a USB stick) and open **MY_DATA**: there's your table, and a graph. Where's warmest? Where's darkest? Want a fresh, empty log? Put `log.delete()` near the top of your program, send it once, then take that line out.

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
Remember the music from the demos in Week 1? That was **Techno:bit**: one micro:bit playing drums, bass and a tune all at once. Blocks can't do that: they're stuck with one sound at a time. The player that runs your song on the micro:bit is written in real **MicroPython**, like the code you're writing today, and MicroPython can mix sounds together. Now **you** make the music, on a web page, and play it on your micro:bit. There's no wrong answer: only what sounds good to you.
1. Open the **Techno:bit tracker: [mtg101.github.io/Techno-bit/tracker](https://mtg101.github.io/Techno-bit/tracker/)**. It opens with a tune: press **▶ Song** to hear it. **Examples** at the top has more songs to play and take apart. **Want to make your own?** Press **▶ Show me** (top left) and watch it make a little song in front of you, key by key (your song comes back afterwards). Then press **New** to start your own. Time runs down the page, and there are 4 tracks side by side: each can play any instrument.
2. Pick an instrument on the right, click a square, and type a note: the bottom row of letters (**Z X C V**...) plays like a piano. **Start with the drums:** a kick every 4 rows and a snare in between. Then add a bass line, then a tune on top. Press **▶ Song** to hear it.
3. **Put it on your micro:bit:** plug it in and press **Send to micro:bit**. The first time, a box pops up: pick your micro:bit and press **Connect**. It plays straight away (**B** stops it). Unplug it, battery pack on: your micro:bit plays your track!
   **Send to micro:bit** doesn't work? Press **Download .hex** and drag the file onto the **MICROBIT** drive.
4. **Take your song home:** press **Share…** at the top, and your song turns into a QR code. Scan it with a phone (yours, or your family's at pickup) and tap the link: the phone plays your song, and **Send this link to your computer** sends it on, by email or a message. At home, the link opens your song in the tracker, ready to play and change. Keep the link safe: your whole song is inside it, and it's the only copy.
- **Change it:** make it faster or slower, try a different instrument, add a second part that plays after the first.
- **With a friend:** take turns on one laptop: one of you makes the drums and bass, the other adds the tune on top.
- **Curious how it works?** Your song is saved as text (**Save song.py** shows you), the page packs it small, and a Python program on the micro:bit reads it and turns it into sound. Ask an assistant to show you.

### Challenges: more Python
Done the 8-ball, the singing and the strip, and want more code? These get harder as you go down. Each starts from a few lines: the rest is up to you. (The [cheat sheet](cheatsheet.md#micropython-weeks-5-and-6-pythonmicrobitorg) and the **Reference** tab have the names.)

1. **A talking thermometer:** press A, and it says the temperature out loud. Speech needs words, so turn the number into words with `str()`:

   ```python
   if button_a.was_pressed():
       speech.say("It is " + str(temperature()) + " degrees")
   ```

   Put it inside a `while True:` loop (with `sleep(100)` at the end). Then make it say "brr" if it's below 18.

2. **A tilt theremin:** a strange instrument you play by tilting. `accelerometer.get_x()` is a number from about -1000 (tilted left) to 1000 (tilted right):

   ```python
   import music
   while True:
       music.pitch(600 + accelerometer.get_x() // 4, 50)
   ```

   **What's `//`?** Dividing, but keeping only the whole number: `7 // 2` is 3, not 3.5. So the tilt (-1000 to 1000) becomes -250 to 250, and the pitch goes from 350 (low) to 850 (high). Change the 4 to 2 for a wider range.

   Make tilting forward and back (`get_y()`) change something too. Button B for silence (`music.stop()`)?

3. **A counting robot:** a variable `count` that goes up each time you press A. Press B, and it says "You pressed it 7 times" (with the real number). Then: it gets bored, and says "Stop it!" after 10.

4. **A maths quiz that talks:** pick two random numbers from 2 to 12 (`random.randint(2, 12)`), and say the question: "What is 7 times 8?". Then show the answer on the screen after 5 seconds. Keep score?

5. **A sound meter on the strip:** `microphone.sound_level()` is a number from 0 (silent) to 255 (very loud). Write a function that turns it into how many lights to light:

   ```python
   def how_many(level):
       return level // 32
   ```

   `return` hands an answer back: `how_many(100)` gives 3. Light that many lights in green, the rest off, in a `while True:`. Sing, clap and whisper at it. (Numbers at 40 or less!)

6. **A talking story where you choose:** the micro:bit tells a story, and at each turn says "Press A to open the door, or B to run away". Make at least three choices before the end. Can your neighbour reach the treasure? This function waits for a button, and hands back which one: use it at every choice.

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
- Unclip the strip and put it and the clips back where an assistant says.
- python.microbit.org has no share links. Everything on this page is here to type in again at home: copy **your own changes** onto paper before you go. More: [Keeping your projects](../saving.md).
- **Want your own micro:bit?** Get a **micro:bit V2 Go** kit: the micro:bit with a USB cable and a battery pack, about **£18 plus postage**, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack). Everything we do in class also works in the simulator at home, for free.

---

[← Week 4](week_4.md) · [All weeks](students.md) · [Week 6 →](week_6.md)
