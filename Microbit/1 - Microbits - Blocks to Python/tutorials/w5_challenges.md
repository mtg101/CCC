# Week 5 · micro:bits: Blocks to Python
## Challenges: more Python
These get harder as you go down. Each starts from a few lines: the rest is up to you. (The [cheat sheet](../cheatsheet.md#micropython-weeks-5-and-6-pythonmicrobitorg) and the **Reference** tab have the names.) Editor: https://python.microbit.org/

![Challenge 6, a story where you choose: the micro:bit tells the story, and A or B picks what happens at every turn, to treasure or a dragon.](../ideas/choose_story.png)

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

   Make tilting forward and back (`get_y()`) change something too. Button B for silence (`music.stop()`)?

3. **A counting robot:** a variable `count` that goes up each time you press A. Press B, and it says "You pressed it 7 times" (with the real number). Then: it gets bored, and says "Stop it!" after 10.

4. **A maths quiz that talks:** pick two random numbers from 2 to 12 (`random.randint(2, 12)`, with `import random`), and say the question: "What is 7 times 8?". Then show the answer on the screen after 5 seconds. Keep score?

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

---

Back to [Week 5's page](../week_5.md).
