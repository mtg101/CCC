# micro:bits: Blocks to Python
## Week 5: Real Python
Week 5 of 6. Real Python today (blocks only once, to find what they can't do). The micro:bit Python editor: https://python.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-5](https://mtg101.github.io/CCC/mb-btp-5)** ([TV version](https://mtg101.github.io/CCC/mb-btp-5/tv))

How every class works: [the course page](README.md#for-students-how-every-class-works). Stuck on a name? The [cheat sheet](cheatsheet.md#micropython-weeks-5-and-6-pythonmicrobitorg) has MakeCode and MicroPython side by side.

**Asking for help?** Say what you're trying to do and what happens instead, like "the micro:bit scrolls an error about line 7, but line 7 looks right to me", not just "it's broken".

Today you use **MicroPython**, the Python that programmers use on the micro:bit, in its own editor. There are no blocks to flip back to, and it can do things MakeCode can't, like **talk**: you'll start with that. (Why bother with real Python? See [the end of the page](#why-real-python).) Struggling with Python? [There's a Blocks way too](#struggling-with-python).

**Coming up, at the end:** this week's big project, a talking adventure: a story your micro:bit tells out loud, where you choose what happens. First, a warm up, to get you there.

### Start here: make it talk
Open https://python.microbit.org/. It starts on its **Home** page: click **New project**, then **Create** (keep the name, or type your own), and, the first time, **Start coding**. Delete the example code, and type:

![python.microbit.org's Home page: My projects, with the big New project button.](images/week_5/new_project.png)

```python
from microbit import *
import speech

speech.say("Hello! I am a micro:bit")
```

The first two lines ask for the parts of Python you need: `from microbit import *` gets everything for the micro:bit (the `*` means "all of it"), and `import speech` adds the talking part (programmers call a part like that a **module**). More on that in [what's different](tutorials/w5_whats_different.md).

Press **▶** on the simulator to try it, then [send it to your micro:bit](#send-it-to-your-microbit). Make it say your name. Make it say something silly. Hard to hear? Show it on the lights too, with `display.scroll("Hello!")`.

MakeCode can't talk: that's one of the [things only real Python can do](#why-real-python).

### Today
Each one opens in a new tab. Go in order.

**Warm up:**
1. **[What's different from MakeCode](tutorials/w5_whats_different.md):** a quick look round the editor, then no "on button pressed" here: a loop that keeps checking instead.
2. **[A talking magic 8-ball](tutorials/w5_talking_8ball.md):** ask it a question and shake it, and it says the answer out loud.
   - Then **[when it goes wrong](tutorials/w5_when_it_goes_wrong.md):** read the error's line number, and make your program tell you what it's doing with `print`.

**This week's big project: a talking adventure**

Everything from the warm up, in one program: your micro:bit tells a story out loud, waits for **A** or **B** at every turn (a loop that keeps checking, in your own function, `choose()`), and plays a sound when you find gold. About 50 lines, built a step at a time, then made your own.

![Today's big project, a talking adventure: from a dark cave, A walks outside to a forest and B lights a torch in a tunnel full of gold; the forest's A climbs a tree to home, and you win; the tunnel's A goes deeper, to a dragon, which lets you past to the forest if you give it your gold.](ideas/choose_story.png)

3. **[A talking adventure](tutorials/w5_story.md):** places to go, gold to find, and a dragon. Then make it your own: new places, pictures, sounds.

**Then, lights:**

4. **[The light strip, in Python](tutorials/w5_light_strip.md):** one strip between two. Write your own function to light it up.

### Struggling with Python?
That's fine. **Make it talk first:** do [Start here](#start-here-make-it-talk) with your partner or an assistant. It's four lines, and your micro:bit talks. Then **[Week 5 in Blocks](tutorials/w5_blocks.md)** stays in MakeCode, where you can build everything in Blocks and flip to see the Python: four sounds at once, the light strip with your own block, and a story you choose with A and B. Ask an assistant if you'd like to switch.

### More
**Finished fast?** The hard ones are at the bottom: the **Sound meter**, **Log data like a scientist** and the **Challenges**.

- **[Find your way round the editor](tutorials/w5_editor.md):** the full tour: where the help is, the hidden extras in **API**, the sensors and the popup list.
- **[Four sounds at once](tutorials/w5_techno.md):** blocks can only play one tune at a time. Send a song from the Techno:bit tracker to your micro:bit and hear MicroPython play four. Then [make your own music](tutorials/w5_techno.md#more-make-your-own-music).
- **[Things only real Python can do](tutorials/w5_real_python_tricks.md):** ready-made animations, pictures with brightness, enormous numbers, backwards words and a dictionary.
- **[Make it sing](tutorials/w5_sing.md):** tunes as lists of notes, and the micro:bit singing words.
  - Then the official **[Frère Jacques loops](https://microbit.org/projects/make-it-code-it/frere-jacques-tune/?editor=python)**: a tune, with loops.
- The official **[Jukebox](https://microbit.org/projects/make-it-code-it/jukebox/?editor=python)**: a different tune on each button, with the same kind of loop as the adventure. Press **Open in Python** on its page to open it in the editor.
- The official **[Clap lights](https://microbit.org/projects/make-it-code-it/clap-lights/?editor=python)**: clap to turn the lights on and off.
- The official **[Sound meter](https://microbit.org/projects/make-it-code-it/sound-meter/?editor=python)**: how noisy is it? A bar chart from the microphone.
- **[Log data like a scientist](tutorials/w5_data_log.md):** the micro:bit writes down the temperature and light on its own, on battery.
  - Then the official **[Sound logger](https://microbit.org/projects/make-it-code-it/sound-logger/?editor=python)**: log how loud it gets, over time.
- **[Challenges: more Python](tutorials/w5_challenges.md):** a talking thermometer, a tilt theremin, a talking maths quiz, a bag of things for your adventure...
- **[A tiny screen](tutorials/w5_tiny_screen.md):** `print`, but on a real screen the size of a stamp. Ask an assistant or the teacher if the club's kit has a **tiny screen** today. If it does, you can try making it show your name, then draw a graph as you turn a knob.
- **Your own idea?** Want to try something an assistant showed the class, or have an idea of your own about this week? Ask an assistant: tell them what you'd like to make.

### Why real Python?
MakeCode's Python is made to flip into blocks, so it can only do what the blocks can. **MicroPython** is the Python programmers really use on the micro:bit, and it's the same language that runs on big computers: what you learn here carries on working, all the way to websites, science and games. Some things only it can do:
- **Talk:** you did it at the start, with `speech`.
- **Four sounds at once:** the [Techno:bit tracker](tutorials/w5_techno.md) plays a whole band (drums, bass, harmony and melody) on one micro:bit. Blocks have one voice.
- **Python's own tricks:** [ready-made animations, pictures with brightness, enormous numbers, backwards words and a dictionary](tutorials/w5_real_python_tricks.md).
- **Bigger programs:** your own functions, lists and loops, as long as you like, like the talking adventure. And no blocks to drag about: once you can type, typing is faster.

Next week's treasure hunt is in MicroPython too, and so are the robots, screens and circuits an assistant can show you.

### Send it to your micro:bit
Try your code in the editor's simulator first. Then plug your micro:bit in with the USB cable and click **Send to micro:bit**.
- **The first time**, follow the steps and pick your micro:bit from the list (like [connecting in MakeCode](../connecting.md)). It's slow the first time, because it puts MicroPython onto your micro:bit.
- **After that,** it goes straight on. Changed your code? Send it again.
- **Send to micro:bit** doesn't work? Click **Save** instead, and drag the file it downloads onto the **MICROBIT** drive.

### Before you go
- **Show your family** what you made at pickup: leave your best program running on your micro:bit.
- **Made a song in the Techno:bit tracker?** Press **Share…** and scan its QR code with a phone (your family's, at pickup): [how](../saving.md#songs-from-the-technobit-tracker).
- Unclip the strip and put it and the clips back where an assistant says.
- **Carry on at home: take your code home as a QR code.** In the editor, click in your code and press **Ctrl+A**, then **Ctrl+C**. Open **[mtg101.github.io/CCC/code](https://mtg101.github.io/CCC/code)**, paste it in (**Ctrl+V**), click **Make the QR code**, and scan it with a phone (your family's, at pickup). Your code is inside the link: nothing is uploaded. [Step by step](../saving.md#the-microbit-python-editor-pythonmicrobitorg-take-your-code-home).
- **Missed this class, or want to play at home?** [The finished code](tutorials/w5_finished_code.md): every program from this week's tutorials, ready to copy and paste. **Not in class:** you learn by typing it and fixing it, so if you're stuck, ask an assistant.

### For families
- **What we did:** Your child moved to real Python (MicroPython, at [python.microbit.org](https://python.microbit.org/)): a micro:bit that talks, a light strip, and a talking choose-your-own-adventure story.
- **At home:** Open the link from the QR code your child made at pickup (send it from the phone to a computer): it shows their code, and how to put it into [python.microbit.org](https://python.microbit.org/). Or start from [the finished code](tutorials/w5_finished_code.md). No micro:bit needed: every project runs in the editor's **simulator**, the picture of a micro:bit on screen. The [Christmas lights guide](christmas_lights.md) works in Python too.
- **Remember the 1980s?** The micro:bit's voice is **SAM** (Software Automatic Mouth), a speech program from 1982 for the Commodore 64, Atari and Apple II, now built into MicroPython. If it sounds like a home computer from the days of the BBC Micro, that's why. Ask your child to make it say something.
- **Want to buy the kit to try at home?**
  - **A micro:bit:** the **micro:bit V2 Go** kit (the micro:bit, a USB cable and a battery pack), about £18 plus postage, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack).
  - **A light strip:** the [M5Stack SK6812 strip](https://thepihut.com/products/m5stack-digital-rgb-led-weatherproof-strip-sk6812), about £6 plus postage, from The Pi Hut.
  - **Leads to plug onto the strip:** [JST leads](https://www.amazon.co.uk/dp/B01DC0KIT2), £11.99 for 10, from Amazon. The wire ends need stripping.
  - **Crocodile leads:** [a pack of 10](https://kitronik.co.uk/products/2485-crocodile-leads-10pk-alligator-clips-with-150mm-leads), £3.60, from Kitronik.
  - Prices checked December 2026.

---

[← Week 4](week_4.md) · [All weeks](README.md#the-six-weeks) · [Week 6 →](week_6.md)
