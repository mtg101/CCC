# Week 5 · micro:bits: Blocks to Python
## Challenges: more Python
Seven programs to make on your own, in https://python.microbit.org/. They get harder as you go down. Each starts from a few lines: the rest is up to you. Start each as a **New project** (on the editor's **Home** page), with `from microbit import *` at the top. Programs that react to buttons need the "keep checking" loop from [What's different from MakeCode](w5_whats_different.md). The [cheat sheet](../cheatsheet.md#micropython-weeks-5-and-6-pythonmicrobitorg) and the editor's **Reference** tab have the names.

1. **A talking thermometer:** press A, and it says the temperature out loud. Speech needs words, so turn the number into words with `str()`:

   ```python
   if button_a.was_pressed():
       speech.say("It is " + str(temperature()) + " degrees")
   ```

   Put `import speech` at the top, and the `if` inside a `while True:` loop (with `sleep(100)` at the end). Then make it say "brr" if it's below 18.

2. **A tilt theremin:** a strange instrument you play by tilting. `accelerometer.get_x()` is a number from about -1000 (tilted left) to 1000 (tilted right):

   ```python
   import music
   while True:
       music.pitch(600 + accelerometer.get_x() // 4, 50)
   ```

   **What's `//`?** Dividing, but keeping only the whole number: `7 // 2` is 3, not 3.5. So the tilt (-1000 to 1000) becomes -250 to 250, and the pitch goes from 350 (low) to 850 (high). Change the 4 to 2 for a wider range.

   Make tilting forward and back (`get_y()`) change something too. Then button B for silence: `music.stop()` on its own won't do it, because the loop starts the next note straight away. Make a variable `playing = True` before the loop; B flips it (`playing = not playing`), and the loop only plays **if** `playing`.

3. **A counting robot:** a variable `count` that goes up each time you press A. Press B, and it says "You pressed it 7 times" (with the real number). Then: it gets bored, and says "Stop it!" after 10.

4. **A maths quiz that talks:** pick two random numbers from 2 to 12 (`random.randint(2, 12)`, with `import random`), and say the question: "What is 7 times 8?". Then show the answer on the screen after 5 seconds. **Keep score:** press **A** if you got it right and **B** if you didn't; shake, and it says your score, and out of how many.

5. **A sound meter on the strip:** `microphone.sound_level()` is a number from 0 (silent) to 255 (very loud). Write a function that turns it into how many lights to light:

   ```python
   def how_many(level):
       return level // 9
   ```

   `return` hands an answer back: `how_many(100)` gives 11 (and the loudest, 255, gives 28). Light that many lights in green, the rest off, in a `while True:`. Sing, clap and whisper at it. (Setting up the strip, and keeping its colour numbers at 40 or less: [the light strip, in Python](w5_light_strip.md).)

6. **A bag of things, for your adventure:** in your [talking adventure](w5_story.md), keep a **list** of what you're carrying. Start with `items = []` (an empty list), `items.append("sword")` when you find one, and at the dragon, `if "sword" in items:` lets you fight it. Try the idea on its own first (put `import speech` at the top):

   ```python
   items = []
   items.append("torch")
   items.append("sword")
   if "sword" in items:
       speech.say("You wave your sword, and the dragon flies away!")
   speech.say("You are carrying " + str(len(items)) + " things.")
   ```

   Then put it in your story: where do you find the sword? What else could you carry?

   ![Challenge 6's bag of things: at the start, items = [] and the bag is empty; you find a torch, and items.append("torch") puts it in; you find a sword, and items.append("sword") puts that in too; at the dragon, if "sword" in items: is true, so you fight it and win.](../ideas/story_bag.png)

7. **A talking door alarm:** ask an assistant for a door sensor and two crocodile leads. Week 2's [door sensor](w2_door_alarm.md) on pin 2 and GND, in Python this time, and it speaks: "Who opened my box?". Start with `pin2.set_pull(pin2.PULL_UP)`, before the loop: then `pin2.read_digital()` is `0` when the magnet's close (shut) and `1` when it moves away (open). In your loop, `if pin2.read_digital() == 1:` say it. Then wait until it's shut again (`while pin2.read_digital() == 1:` with a `sleep(100)` inside), or it says it again and again. Then: a different thing to say each time, from a list.

---

Back to [Week 5's page](../week_5.md).
