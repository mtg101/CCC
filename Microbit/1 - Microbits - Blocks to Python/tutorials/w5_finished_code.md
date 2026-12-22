# Week 5 · micro:bits: Blocks to Python
## Finished code: Real Python
> **Only for a class you missed, or to play with at home.** In class, don't copy and paste: you learn by typing the code and fixing it. Stuck? Ask an assistant.

Every program from Week 5's tutorials, finished, ready to copy and paste. (Not the challenges: they're yours to work out.)

**How to use it:**
1. Open the micro:bit Python editor, https://python.microbit.org/, and start a **New project** (on its **Home** page: **New project**, then **Create**).
2. Click in the code, select it all (**Ctrl+A**) and paste over it (**Ctrl+V**).
3. Try it in the simulator, then [send it to your micro:bit](../week_5.md#send-it-to-your-microbit).

### Start here: make it talk
From: [Week 5's page](../week_5.md)

```python
from microbit import *
import speech

speech.say("Hello! I am a micro:bit")
```

### What's different: the button loop
From: [its tutorial](w5_whats_different.md)

```python
from microbit import *

while True:
    if button_a.was_pressed():
        display.show(Image.HEART)
    sleep(100)
```

### A talking magic 8-ball
From: [its tutorial](w5_talking_8ball.md)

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

### Your turn: press A to ask (one answer: yours can be different)
From: [its tutorial](w5_talking_8ball.md)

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
    if button_a.was_pressed():
        speech.say("Ask me a question")
    if button_b.was_pressed():
        speech.say("I know everything")
    sleep(100)
```

### When it goes wrong: the 8-ball with print
From: [its tutorial](w5_when_it_goes_wrong.md)

```python
from microbit import *
import speech
import random

answers = ["Yes", "No", "Maybe", "Ask me later", "Definitely",
           "No way", "Of course", "I don't think so"]

while True:
    if accelerometer.was_gesture('shake'):
        display.show(Image.SURPRISED)
        answer = random.choice(answers)
        print("Shaken! Picked:", answer)
        speech.say(answer)
        display.clear()
    sleep(100)
```

### The light strip, in Python
From: [its tutorial](w5_light_strip.md). Needs the light strip clipped on, as its tutorial shows.

```python
from microbit import *
import neopixel

np = neopixel.NeoPixel(pin1, 30)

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

### A talking adventure (Steps 1 to 4)
From: [its tutorial](w5_story.md)

```python
from microbit import *
import speech
import music
import random

def choose():
    button_a.was_pressed()
    button_b.was_pressed()
    display.show("?")
    while True:
        if button_a.was_pressed():
            display.clear()
            return "A"
        if button_b.was_pressed():
            display.clear()
            return "B"
        sleep(50)

gold = 0
place = "cave"
while True:
    if place == "cave":
        speech.say("You are in a dark cave. Press A to walk outside, or B to light a torch.")
        if choose() == "A":
            place = "forest"
        else:
            place = "tunnel"
    elif place == "forest":
        speech.say("You are in a forest. Press A to climb a tree, or B to go back into the cave.")
        if choose() == "A":
            place = "home"
        else:
            place = "cave"
    elif place == "tunnel":
        speech.say("Your torch lights up a tunnel full of gold!")
        gold = gold + random.randint(1, 10)
        music.play(music.POWER_UP)
        speech.say("Press A to go deeper, or B to go back.")
        if choose() == "A":
            place = "dragon"
        else:
            place = "cave"
    elif place == "dragon":
        display.show(Image.ANGRY)
        speech.say("A dragon! Press A to run, or B to give it your gold.")
        if choose() == "B" and gold > 0:
            speech.say("The dragon takes the gold, and lets you past.")
            gold = 0
            place = "forest"
        else:
            speech.say("The dragon chases you all the way back to the cave!")
            place = "cave"
    elif place == "home":
        display.show(Image.HAPPY)
        speech.say("From the top of the tree, you can see your way home. You win, with " + str(gold) + " gold coins!")
        break
```

### Real Python: ready-made animations
From: [its tutorial](w5_real_python_tricks.md)

```python
from microbit import *
display.show(Image.ALL_CLOCKS, loop=True, delay=100)
```

### Real Python: pictures with brightness
From: [its tutorial](w5_real_python_tricks.md)

```python
from microbit import *
ghost = Image("09990:90909:99999:99999:90909")
display.show(ghost)
ghost2 = Image("09990:95959:99999:99999:90909")
display.show([ghost, ghost2], delay=300, loop=True)
```

### Real Python: enormous numbers
From: [its tutorial](w5_real_python_tricks.md)

```python
from microbit import *
display.scroll(2 ** 100)
display.scroll(9 ** 50)
```

### Real Python: word tricks
From: [its tutorial](w5_real_python_tricks.md)

```python
from microbit import *
import speech
word = "hello"
display.scroll("".join(reversed(word)))
speech.say(word.upper())
display.scroll("".join(reversed("racecar")))
```

### Real Python: a dictionary
From: [its tutorial](w5_real_python_tricks.md)

```python
from microbit import *
import speech
sounds = {"cat": "meow", "dog": "woof", "cow": "moo"}
speech.say(sounds["dog"])
import random
while True:
    if button_a.was_pressed():
        name = random.choice(list(sounds))
        speech.say(sounds[name])
    sleep(100)
```

### Make it sing
From: [its tutorial](w5_sing.md)

```python
from microbit import *
import music

music.play(music.NYAN)
music.play(["C4:4", "D4", "E4", "C4", "C4", "D4", "E4", "C4"])
```

### Log data like a scientist
From: [its tutorial](w5_data_log.md)

```python
from microbit import *
import log

log.set_labels("temperature", "light", timestamp=log.SECONDS)

while True:
    log.add({"temperature": temperature(), "light": display.read_light_level()})
    display.show(Image.YES)
    sleep(10000)
```

---

Back to [Week 5's page](../week_5.md).
