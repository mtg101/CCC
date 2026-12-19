# Week 5 · micro:bits: Python Hackers
## A radio door, and break in
In your team of 3, with your team's radio group. The Python editor: https://python.microbit.org/

![A replay attack: the key fob sends open swordfish to the door. Eve, the spy, hears it and copies it, then sends the same message herself, and the door opens.](../ideas/replay_attack.png)

Three jobs, one each, on your own micro:bits. Swap jobs each time you move on down the page, so everyone does each one. The **spy** gets the breadboard with the screen, if you can: the others read theirs under **Show serial**.
- **The door:** it opens when it hears the right message.
- **The key fob:** its owner presses **A** to open the door.
- **The spy:** listens, and tries to get in without the key. Security people always call the spy **Eve** (she eavesdrops), and the two who want to talk safely **Alice** and **Bob**.

**The door:**

```python
from microbit import *
import radio
import music
import oled

radio.on()
radio.config(group=7)

def open_door():
    oled.clear()
    oled.text("DOOR OPEN", 0, 0, size=2)
    oled.show()
    display.show(Image.YES)
    music.pitch(1047, 300, pin=None)
    sleep(3000)
    oled.clear()
    oled.text("Locked", 0, 0, size=2)
    oled.show()
    display.clear()

while True:
    message = radio.receive()
    if message == "open":
        open_door()
```

**The key fob** (no screen needed; a battery pack lets you walk about with it):

```python
from microbit import *
import radio

radio.on()
radio.config(group=7)

while True:
    if button_a.was_pressed():
        radio.send("open")
```

Press the fob's **A**: the door opens for 3 seconds, then locks again.

### Spy, and break in
**The spy** shows every message it hears, remembers the last one, and **B** sends it again:

```python
from microbit import *
import radio
import oled

radio.on()
radio.config(group=7)
heard = ""

while True:
    message = radio.receive()
    if message:
        heard = message
        oled.clear()
        oled.text("Heard: " + message, 0, 0)
        oled.show()
    if button_b.was_pressed():
        radio.send(heard)
        oled.text("Sent it again!", 0, 20)
        oled.show()
```

1. The key fob opens the door. The spy's screen says **Heard: open**. Now the spy knows the secret.
2. The spy presses **B**. **The door opens!** The spy never needed the key: it just recorded the key's message and played it back. This is called a **replay attack**.
3. And the door can't tell who sent it. Pretending to be someone else is called **spoofing**.

### A secret word
Fix the door: it only opens for a secret word. Change the fob to send `"open swordfish"` (or your own secret, 29 letters at most), and the door to check for it:

```python
    if message == "open swordfish":
```

Now try the spy again. Did the secret word help? (The spy heard the secret word too, and replays it all the same.) **A secret that's shouted across the room isn't a secret.**

---

Done? Go back to the tab with [Week 5's page](../week_5.md) for the next one: [a rolling code](w5_rolling_code.md).
