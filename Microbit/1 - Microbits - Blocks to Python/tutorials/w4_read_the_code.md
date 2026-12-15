# Week 4 · micro:bits: Blocks to Python
## Read the code: what will it do?
Programmers read code much more than they write it. Here are five short programs. For each one:
1. **Don't type it yet.** Read it together, and write down what you think the micro:bit will show.
2. Type it into a **New Project** in MakeCode (https://makecode.microbit.org/), in **Python** (the switch at the top: if it says **JavaScript**, click the arrow ▾ and pick **Python**).
3. Watch the simulator. Were you right? If not, work out why.

![Read the code first: a student looks at the code and guesses what the micro:bit will show, then runs it to check.](../ideas/read_the_code.png)

**1.**

```python
x = 2
x = x + 3
x = x * 2
basic.show_number(x)
```

**2.**

```python
for i in range(3):
    basic.show_number(i)
```

**3.** (`len(words)` is how many things are in the list.)

```python
words = ["cat", "dog", "fish"]
basic.show_string(words[len(words) - 1])
```

**4.**

```python
total = 0
for n in range(1, 5):
    total = total + n
basic.show_number(total)
```

**5.**

```python
lights = 0
for y in range(5):
    for x in range(5):
        lights = lights + 1
basic.show_number(lights)
```

Now write one for your partner: a short program that does something surprising. Can they work out what it shows before running it?

---

Back to [Week 4's page](../week_4.md).
