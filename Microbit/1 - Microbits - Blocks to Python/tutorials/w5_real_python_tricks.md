# Week 5 · micro:bits: Blocks to Python
## Things only real Python can do
MakeCode can't do any of these. Each is a line or two: try them in a new file, one at a time (keep `from microbit import *` at the top). Editor: https://python.microbit.org/

### Ready-made animations
A clock hand going round, then a spinning arrow.

```python
display.show(Image.ALL_CLOCKS, loop=True, delay=100)
```

Change it to `Image.ALL_ARROWS`. Make it spin faster.

### Pictures with brightness
In MakeCode each light is on or off. Here it's **0** (off) to **9** (full brightness), one number per light, five per row, with `:` between the rows:

```python
ghost = Image("09990:90909:99999:99999:90909")
display.show(ghost)
```

Draw your own. Make one that fades, with 9s, 5s and 1s. Then put two pictures in a list and animate them: `display.show([ghost, ghost2], delay=300, loop=True)`.

### Enormous numbers
`**` means "to the power of", so `2 ** 100` is 2 times itself 100 times.

```python
display.scroll(2 ** 100)
```

Count the digits as they go past! MakeCode gets numbers this big wrong. Try `9 ** 50`.

### Word tricks
`[::-1]` turns words backwards, and `.upper()` makes them SHOUT.

```python
import speech
word = "hello"
display.scroll(word[::-1])
speech.say(word.upper())
```

Make it say your name backwards. What does `"racecar"[::-1]` give?

### Stretch: a dictionary
A list you look things up in by name, not by number. MakeCode's Python can't do these:

```python
import speech
sounds = {"cat": "meow", "dog": "woof", "cow": "moo"}
speech.say(sounds["dog"])
```

Add more animals. Then: button A says a random one (`import random`; `name = random.choice(list(sounds))` picks an animal, then say `sounds[name]`).

---

Back to [Week 5's page](../week_5.md).
