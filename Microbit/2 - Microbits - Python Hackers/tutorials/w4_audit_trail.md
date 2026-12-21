# Week 4 · micro:bits: Python Hackers
## A door with an audit trail
Keep the card reader in. The Python editor: https://python.microbit.org/

![The door's log on the screen, after touching the logo: Last 3: 0:12 IN Ada, 0:40 DENIED 98765, 1:15 IN Ada. Show serial shows the whole log.](../ideas/audit_log.png)

A real door has a list of the cards that are allowed in, and an **audit trail**: a log of every swipe, allowed or not, with the time. Change the code to this, with **your** card numbers in the list, and your names (or made-up ones). **Your box has a card and a key fob:** read both, put the card's number in the list with a name, and keep the fob out as a stranger's, to test that the door says no:

```python
from microbit import *
import music
import oled
import cards

allowed = [123456789]
names = ["Ada"]
log = []

def time_now():
    seconds = running_time() // 1000
    return str(seconds // 60) + ":" + str(seconds % 60)

def add_to_log(what):
    entry = time_now() + " " + what
    log.append(entry)
    print(entry)

def who(card):
    for i in range(len(allowed)):
        if allowed[i] == card:
            return names[i]
    return ""

def ready():
    oled.clear()
    oled.text("Swipe your card", 0, 0)
    oled.show()

def show_log():
    oled.clear()
    oled.text("Last 3:", 0, 0)
    y = 10
    for entry in log[-3:]:
        oled.text(entry, 0, y)
        y = y + 10
    oled.show()
    sleep(3000)
    ready()

def swipe(card):
    name = who(card)
    oled.clear()
    if name != "":
        add_to_log("IN " + name)
        oled.text("Welcome, " + name + "!", 0, 0)
        oled.show()
        music.pitch(1047, 200, pin=None)
    else:
        add_to_log("DENIED " + str(card))
        oled.text("ACCESS DENIED", 0, 0)
        oled.show()
        music.pitch(131, 600, pin=None)
    sleep(2000)
    ready()

ready()
while True:
    card = cards.read()
    if card:
        swipe(card)
    if pin_logo.is_touched():
        show_log()
    sleep(100)
```

- Two **lists** that line up: `allowed[0]` belongs to `names[0]`, `allowed[1]` to `names[1]`.
- `who()` looks through the list, one card at a time. Found it? It **returns** the name straight away. Got to the end without finding it? It returns `""`: nobody.
- Try a card that isn't in the list: **ACCESS DENIED**, and the log keeps its number.
- Touch the **logo** (the gold face on the front) to see the last three entries. `log[-3:]` means "the last three": negative numbers count from the end of the list.
- Leave the cable in and click **Show serial** to watch the whole log arrive as people swipe: `print` sends each entry to the laptop.
- The loop is short because the jobs are in functions: `swipe()`, `show_log()` and `ready()` (the "swipe your card" screen). Each one says what it does.
- The micro:bit has no real clock: `running_time()` counts from when it was switched on. Real systems use a proper clock, with the date.

---

Done? Go back to the tab with [Week 4's page](../week_4.md) for the next one: [add a burglar alarm](w4_burglar_alarm.md).
