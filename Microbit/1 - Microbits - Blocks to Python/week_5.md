# micro:bits: Blocks to Python
## Week 5: Real Python
Week 5 of 6. No blocks today! The micro:bit Python editor: https://python.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-5](https://mtg101.github.io/CCC/mb-btp-5)** ([TV version](https://mtg101.github.io/CCC/mb-btp-5/tv))

How every class works, and how to ask for help: [the course page](students.md). Stuck on a name? The [cheat sheet](cheatsheet.md#micropython-weeks-5-and-6-pythonmicrobitorg) has MakeCode and MicroPython side by side.

**Asking for help?** Say what you're trying to do and what happens instead, like "the micro:bit scrolls an error about line 7, but line 7 looks right to me", not just "it's broken".

Today you use **MicroPython**, the Python that programmers use on the micro:bit, in its own editor. There are no blocks to flip back to, and it can do things MakeCode can't: like **talk**.

### Start here: make it talk
Open https://python.microbit.org/, delete what's there, and type:

```python
from microbit import *
import speech

speech.say("Hello! I am a micro:bit")
```

Press **▶** on the simulator to try it, then [send it to your micro:bit](#send-it-to-your-microbit). Make it say your name. Make it say something silly.

![Today's main build, the talking magic 8-ball, in python.microbit.org's simulator: shaken, it shows a surprised face while it says the answer.](images/week_5/8ball.png)

### Today
Each one opens in a new tab. Go in order.

**Official** ones are the micro:bit makers' own projects (from the Micro:bit Educational Foundation): on its page, pick the **Python** tab and press **Open in Python**: it opens in python.microbit.org, ready to send. Then try its **Improve it** ideas.

**Warm up:**
1. **[Find your way round the editor](tutorials/w5_editor.md):** where the help is, the simulator, and the popup list.
2. **[What's different from MakeCode](tutorials/w5_whats_different.md):** no "on button pressed" here: a loop that keeps checking instead.
   - Then the official **[Jukebox](https://microbit.org/projects/make-it-code-it/jukebox/?editor=python)**: a different tune on each button, with the same kind of loop.
3. **[A talking magic 8-ball](tutorials/w5_talking_8ball.md):** your Week 4 8-ball, but it says the answer out loud.
   - Then **[when it goes wrong](tutorials/w5_when_it_goes_wrong.md):** read the error's line number, and make your program tell you what it's doing with `print`.
4. **[The light strip, in Python](tutorials/w5_light_strip.md):** one strip between two. Write your own function to light it up.

**This week's big project:**

5. **[A talking adventure](tutorials/w5_story.md):** a story it tells out loud, where A or B chooses what happens: places, gold and a dragon. Then make it your own.

### More
- **[Challenges: more Python](tutorials/w5_challenges.md):** a talking thermometer, a tilt theremin, a talking maths quiz, a bag of things for your adventure...
- **[Things only real Python can do](tutorials/w5_real_python_tricks.md):** ready-made animations, pictures with brightness, enormous numbers, backwards words and a dictionary.
- **[Make it sing](tutorials/w5_sing.md):** tunes as lists of notes, and the micro:bit singing words.
  - Then the official **[Frère Jacques loops](https://microbit.org/projects/make-it-code-it/frere-jacques-tune/?editor=python)**: a tune, with loops.
- **[The Techno:bit tracker](tutorials/w5_techno.md):** four sounds at once, only possible in real MicroPython: play its songs on your micro:bit (and make your own at home).
- The official **[Clap lights](https://microbit.org/projects/make-it-code-it/clap-lights/?editor=python)**: clap to turn the lights on and off.
- The official **[Sound meter](https://microbit.org/projects/make-it-code-it/sound-meter/?editor=python)**: how noisy is it? A bar chart from the microphone.
- **[Log data like a scientist](tutorials/w5_data_log.md):** the micro:bit writes down the temperature and light on its own, on battery.
  - Then the official **[Sound logger](https://microbit.org/projects/make-it-code-it/sound-logger/?editor=python)**: log how loud it gets, over time.

### Send it to your micro:bit
Try your code in the editor's simulator first. Then plug your micro:bit in with the USB cable and click **Send to micro:bit**.
- **The first time**, follow the steps and pick your micro:bit from the list (like [connecting in MakeCode](../connecting.md)). It's slow the first time, because it puts MicroPython onto your micro:bit.
- **After that,** it goes straight on. Changed your code? Send it again.
- **Send to micro:bit** doesn't work? Click **Save** instead, and drag the file it downloads onto the **MICROBIT** drive.

### Before you go
- Leave your best program running on your micro:bit, and show your family what you made when they pick you up!
- Unclip the strip and put it and the clips back where an assistant says.
- python.microbit.org has no share links. Everything on this week's pages is there to type in again at home: copy **your own changes** onto paper before you go. More: [Keeping your projects](../saving.md).
- **Missed this class, or want to play at home?** [The finished code](tutorials/w5_finished_code.md): every program from this week's tutorials, ready to copy and paste. **Not in class:** you learn by typing it and fixing it, so if you're stuck, ask an assistant.

---

[← Week 4](week_4.md) · [All weeks](students.md) · [Week 6 →](week_6.md)
