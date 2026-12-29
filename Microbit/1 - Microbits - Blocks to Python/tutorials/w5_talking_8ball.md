# Week 5 · micro:bits: Blocks to Python
## A talking magic 8-ball
Ask it a question, shake it, and it says an answer out loud (its answers are a list, like Week 4's codebook). A new program: start a **New project** in https://python.microbit.org/ (on its **Home** page: **New project**, then **Create**), delete what's there, and type this in.

![The talking 8-ball in python.microbit.org's simulator: shaken, it shows a surprised face while it says the answer.](../images/week_5/8ball.png)

`answers` is a **list**: lots of things in one variable, in square brackets. `random.choice` picks one of them. A long list can carry on onto the next line: Python knows it isn't finished until the `]`. The loop keeps checking for a shake (more on that loop in [What's different from MakeCode](w5_whats_different.md)).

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

**Predict first:** what do you think the lights will show while it's talking? And when it's finished?

**Test it:** in the simulator, press **▶**, then the **▷** next to **shake** under the micro:bit. You should see a surprised face and hear an answer. Then [send it to your micro:bit](../week_5.md#send-it-to-your-microbit) and shake that. The speech is quiet and robotic: hold the micro:bit near your ear. **Can't hear it?** Show the words on the lights too: keep the answer in a variable, `answer = random.choice(answers)`, then `speech.say(answer)` and `display.scroll(answer)`.

A message scrolls across the lights instead? That's an error: see [When it goes wrong](w5_when_it_goes_wrong.md), next.

### Your turn: press A to ask
No code to copy this time: write it yourself. Press **A**, and the 8-ball says "Ask me a question" out loud. Press **B**, and it says something of your own.

**Hint:** it's the button program from [What's different](w5_whats_different.md): an `if` for each button, inside the same loop as the shake, with `speech.say` instead of a picture.

**Stuck?** Ask the person next to you first, then an assistant.

### Change it
- Your own answers (20 of them!).
- A different face for thinking.

---

Done? Go back to the tab with [Week 5's page](../week_5.md) for the next one: [when it goes wrong](w5_when_it_goes_wrong.md).
