# Week 5 · micro:bits: Blocks to Python
## When it goes wrong
Two ways to find bugs, tried out on your talking magic 8-ball. Don't have it? Type it in from [A talking magic 8-ball](w5_talking_8ball.md) first. Editor: https://python.microbit.org/

![What you'll get: the serial panel under the simulator, after four shakes: four lines, each Shaken! Picked: and an answer. Your program telling you what it's doing.](../images/week_5/serial.png)

In Blocks, lots of mistakes were impossible: a block only clicks in where it fits. Typing gives you many more ways to get it wrong, and that's normal. A **bug** is a mistake in the code. Real programmers spend a big part of their time **debugging**: finding out why the code doesn't do what they meant. There are two kinds of bug:
- **It stops with an error.** Python can't run a line: a typo, a missing bracket, a name it doesn't know.
- **It runs, but does the wrong thing.** No error at all, so Python can't help you. You have to find out what the code is *really* doing.

### Errors: read the line number
When a running program hits an error, the micro:bit **scrolls a message across its lights**, like `line 12 NameError`. The message can be confusing, but the **line number** tells you where to look: the editor numbers every line down the left. Check that line, and the one above it.

**Try it:** in your 8-ball, misspell `answers` as `anwsers` on the `random.choice` line. **Predict first:** will it go wrong as soon as you press **▶**, or only when you shake it? Press **▶** and shake it in the simulator (then on your micro:bit, if you like: [send it](../week_5.md#send-it-to-your-microbit)), and watch. Which line does it say? (The editor may spot it first, with a red squiggle: run it anyway, and read the line number.) (`NameError` means "I don't know that name".) Fix it.

### Wrong answers: make it tell you, with `print`
In Week 4, MakeCode's **debugger** let you run your code one line at a time and watch the variables. This editor doesn't have one. So programmers use the oldest trick there is, and it works on every computer: make the program **tell you what it's doing**.

`print` sends a line of text from the micro:bit back to the laptop (not to the lights). The text arrives in a panel called **serial**: think of it as a message channel along the USB cable.

1. In your 8-ball, swap the line `speech.say(random.choice(answers))` for these three, pushed in as far as the line they replace:

   ```python
           answer = random.choice(answers)
           print("Shaken! Picked:", answer)
           speech.say(answer)
   ```

   Now the answer goes into a variable first, so you can both `print` it and say it.
2. **In the simulator:** press **▶**, click **Show serial** under the micro:bit, then press the **▷** next to **shake** a few times. Each shake writes a line, like `Shaken! Picked: Maybe`. Nothing there? Press **▶** first, then shake.
3. **On a real micro:bit:** [send your code to it](../week_5.md#send-it-to-your-microbit), keep the cable plugged in, and click **Show serial**. Shake it, and watch the lines arrive.

### How to use it to find a bug
Pick the variable you're unsure about, `print` it just before the line that goes wrong, and run it. Is the number or word what you expected? If not, the bug is earlier: move your `print` up, and try again. Once it's fixed, take the `print` lines out (or leave them: they don't show on the lights).

---

Done? Go back to the tab with [Week 5's page](../week_5.md) for the next one: [the light strip, in Python](w5_light_strip.md).
