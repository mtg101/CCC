# Week 5 · micro:bits: Blocks to Python
## A talking adventure: you choose what happens
The micro:bit tells a story out loud, and at every turn you choose: **A** or **B**. Walk outside or light a torch? Run from the dragon, or hand over your gold? Build it a step at a time in https://python.microbit.org/, then make the story your own.

![The talking adventure you'll build: from a dark cave, A walks outside to a forest and B lights a torch in a tunnel full of gold; the forest's A climbs a tree to home, and you win; the tunnel's A goes deeper, to a dragon, which lets you past to the forest if you give it your gold.](../ideas/choose_story.png)

By the end it's about 50 lines, with places to go, gold to find and a dragon. Test each step in the simulator before the next: press **▶**, then the buttons under the micro:bit.

### Step 1: tell it
A new program: start a **New project** in https://python.microbit.org/ (on its **Home** page: **New project**, then **Create**), delete what's there, and type:

```python
from microbit import *
import speech

speech.say("You wake up in a dark cave.")
```

**Did it work?** It talks! Change the words to start your own story.

### Step 2: a choice
`choose()` is a function that shows a `?` and waits for a button, then hands back (`return`s) which one: `"A"` or `"B"`. You'll use it at every choice. **Replace** your program with this:

```python
from microbit import *
import speech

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

speech.say("You wake up in a dark cave. Press A to walk outside, or B to go back to sleep.")
if choose() == "A":
    speech.say("You step out into a forest.")
else:
    speech.say("Zzzzz.")
```

**Predict first:** what do you think happens if you press **A** while it's still talking, before the `?` shows? Try it, then read on.

- **The first two lines forget any presses from before.** `was_pressed()` remembers a press until something asks, so a press made while it was still talking would answer straight away, before you'd heard the choice. Asking once, and ignoring the answer, wipes it.
- **`return`** hands back the answer and leaves the function straight away, so it stops the `while True` inside it too.
- **`def choose` goes at the top**, above the story: Python runs from the top down, so a function has to be written before the line that uses it.

**Did it work?** Wait for the `?`, then press **A** or **B**. A choice inside a choice inside a choice would soon get very indented, though. Step 3 has a better way.

### Step 3: places to go
Each place in the story gets a name, and a variable, `place`, remembers where you are. A loop keeps going: say what's here, let them choose, and change `place` to where they go next. The story can go back to a place, so you can go round in circles, like a real adventure. Keep `def choose():` and its lines, and **replace** everything **below** it (the `speech.say` and the `if`/`else`) with this:

```python
place = "cave"
while True:
    if place == "cave":
        speech.say("You are in a dark cave. Press A to walk outside, or B to go back to sleep.")
        if choose() == "A":
            place = "forest"
    elif place == "forest":
        speech.say("You are in a forest. Press A to climb a tree, or B to go back into the cave.")
        if choose() == "A":
            place = "home"
        else:
            place = "cave"
    elif place == "home":
        display.show(Image.HAPPY)
        speech.say("From the top of the tree, you can see your way home. You win!")
        break
```

- **`if`, `elif`, `elif`:** only one place's part runs each time round the loop: the one whose name is in `place`.
- **`break`** stops the loop: the end of the story.
- In the cave, B doesn't change `place`, so you're still in the cave next time round.
- **Call `choose()` once at each choice.** Each `if` uses it once, and `else` catches the other button. Writing `if choose() == "A":` and then `elif choose() == "B":` waits for **two** presses. Need it more than once? Keep the answer in a variable first: `answer = choose()`, then `if answer == "A":`.

**Did it work?** Find your way home: A, then A. Then try B in the cave, and B in the forest.

**That's a whole game already.** Out of time? Stop here, and you've made an adventure. Steps 4 and 5 add more if you have time.

### Step 4: gold, and a dragon
Two new places, a tunnel and a dragon, and gold to carry. At the top, under `import speech`:

```python
import music
import random
```

Above `place = "cave"`, a variable for your gold:

```python
gold = 0
```

**Replace** the cave, so B lights a torch instead of going back to sleep:

```python
    if place == "cave":
        speech.say("You are in a dark cave. Press A to walk outside, or B to light a torch.")
        if choose() == "A":
            place = "forest"
        else:
            place = "tunnel"
```

Add the two new places, just above `elif place == "home":`. `random.randint(1, 10)` picks a number from 1 to 10: how much gold you find.

```python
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
```

And when you get home, it tells you how much gold you've got. Speech needs words, so `str()` turns the number into words, and `+` sticks the pieces of words together (only words: that's why the number goes through `str()` first). **Replace** the `speech.say` line under `home` with:

```python
        speech.say("From the top of the tree, you can see your way home. You win, with " + str(gold) + " gold coins!")
```

**Did it work?** Get to the tunnel, then past the dragon. Then the puzzle: can you get home **with** your gold? Then **[send it to your micro:bit](../week_5.md#send-it-to-your-microbit)**, and let someone else play your story. The micro:bit's speech is quiet: hold it near your ear.

### Step 5: make it yours
It's your story now. Some ideas:
- **New places:** a river, a castle, a shop that sells a sword for 5 gold. Each one is another `elif place == ...:`, and a way in from somewhere else.
  - **An `elif` for every place?** After a few, does it feel like there must be a simpler way? There is, if you know the trick: write every place down in one list: what it says, and where A and B go. That's your **data**. Then one short piece of code works for every place. Clever recipes like that (programmers call them **algorithms**), and good ways to lay out your ingredients (your data), are what the club's **Python course** teaches, with another teacher, on Raspberry Pis (small, cheap computers for learning to code).
- **Pictures:** a picture for each place: a ready-made one (`display.show(Image.DUCK)`), or your own, with a number from 0 (off) to 9 (brightest) for each light, five rows of five, with `:` between the rows: `display.show(Image("09090:99999:99999:09990:00900"))` is a heart.
- **Sounds:** `music.play(music.DADADADUM)` for the dragon. The built-in tunes are in the editor's **Reference** tab, under Music.
- **Luck:** `random.choice(["left", "right"])`: does the dragon go left or right?
- **Swap with the person next to you:** play each other's stories. Can they get home?

---

Done? Go back to the tab with [Week 5's page](../week_5.md) for the next one: [the light strip, in Python](w5_light_strip.md).
