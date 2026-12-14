# Week 4 · micro:bits: Blocks to Python
## Read the code: what will it do?
Programmers read code much more than they write it. For each one: **don't type it yet**. Read it together and write down what you think the micro:bit will show. Then type it in (MakeCode, in Python: https://makecode.microbit.org/) and check. Were you right? If not, work out why.

![Read the code first: a student looks at the code and guesses what the micro:bit will show, then runs it to check.](../ideas/read_the_code.png)

```python
x = 2
x = x + 3
x = x * 2
basic.show_number(x)
```

```python
for i in range(3):
    basic.show_number(i)
```

```python
words = ["cat", "dog", "fish"]
basic.show_string(words[len(words) - 1])
```

```python
total = 0
for n in range(1, 5):
    total = total + n
basic.show_number(total)
```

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
