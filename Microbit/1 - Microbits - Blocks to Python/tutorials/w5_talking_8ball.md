# Week 5 · micro:bits: Blocks to Python
## A talking magic 8-ball
Your Week 4 magic 8-ball, but it says the answer out loud. Editor: https://python.microbit.org/

![The talking 8-ball in python.microbit.org's simulator: shaken, it shows a surprised face while it says the answer.](../images/week_5/8ball.png)

`random.choice` picks one thing from a list. And look at the loop: it's the "keep checking" loop from [What's different from MakeCode](w5_whats_different.md), checking for a shake.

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

In the simulator, press **▶**, then the **▷** next to **shake** under the micro:bit. The speech is quiet and robotic: hold the real micro:bit near your ear.

### Change it
- Your own answers (20 of them!).
- A different face for thinking.
- Make it say "Ask me a question" when you press A.

---

Done? Go back to the tab with [Week 5's page](../week_5.md) for the next one: [when it goes wrong](w5_when_it_goes_wrong.md).
