# Week 5 · micro:bits: Blocks to Python
## Things only real Python can do
Five short tricks MakeCode can't do. Try them one at a time: start a **New project** in https://python.microbit.org/ (on its **Home** page: **New project**, then **Create**), delete everything except `from microbit import *` at the top, put the trick under it, and press **▶** on the simulator.

![The first trick in the simulator: a clock hand going round and round on the micro:bit's lights.](../images/week_5/clocks.gif)

### Ready-made animations
A clock hand going round, then a spinning arrow.

```python
display.show(Image.ALL_CLOCKS, loop=True, delay=100)
```

Change it to `Image.ALL_ARROWS`. Make it spin faster.

### Pictures with brightness
In MakeCode's pictures each light is on or off. Here a picture can have a brightness for every light: it's **0** (off) to **9** (full brightness), one number per light, five per row, with `:` between the rows:

```python
ghost = Image("09990:90909:99999:99999:90909")
display.show(ghost)
```

Draw your own. Make one that fades, with 9s, 5s and 1s. Then make a second picture, `ghost2`, and put the two in a list to animate them: `display.show([ghost, ghost2], delay=300, loop=True)`.

### Enormous numbers
`**` means "to the power of", so `2 ** 100` is 100 twos multiplied together.

```python
display.scroll(2 ** 100)
```

Count the digits as they go past! MakeCode gets numbers this big wrong. Try `9 ** 50`.

### Word tricks
`reversed` takes the letters backwards, `"".join` sticks them back together into a word, and `.upper()` makes it SHOUT.

```python
import speech
word = "hello"
display.scroll("".join(reversed(word)))
speech.say(word.upper())
```

Make it say your name backwards. What does `"racecar"` give backwards?

### Stretch: a dictionary
A list you look things up in by name, not by number:

```python
import speech
sounds = {"cat": "meow", "dog": "woof", "cow": "moo"}
speech.say(sounds["dog"])
```

Add more animals. Then: button A says a random one. `name = random.choice(list(sounds))` picks an animal (with `import random`), then say `sounds[name]`. To check for button A, use a loop like [What's different from MakeCode](w5_whats_different.md)'s.

---

Back to [Week 5's page](../week_5.md).
