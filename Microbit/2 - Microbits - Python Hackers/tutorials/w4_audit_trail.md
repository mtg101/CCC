# Week 4 · micro:bits: Python Hackers
## A door with an audit trail
Keep the card reader in. MakeCode: https://makecode.microbit.org/

![The door's log on the screen, after touching the logo: Last 3: 0:12 IN Ada, 0:40 DENIED 98765, 1:05 IN Ada.](../ideas/audit_log.png)

A real door has a list of the cards that are allowed in, and an **audit trail**: a log of every swipe, allowed or not, with the time. Change the code to this, with **your** card numbers in the list, and your names (or made-up ones). **Your box has a card and a key fob:** read both, put the card's number in the list with a name, and keep the fob out as a stranger's, to test that the door says no:

```python
MFRC522.init()
OLED.init(128, 64)
cards = [123456789]
names = ["Ada"]
log: List[str] = []

def time_now():
    seconds = input.running_time() // 1000
    return str(seconds // 60) + ":" + str(seconds % 60)

def add_to_log(what):
    entry = time_now() + " " + what
    log.append(entry)
    serial.write_line(entry)

def who(card):
    for i in range(len(cards)):
        if cards[i] == card:
            return names[i]
    return ""

def on_logo_pressed():
    OLED.clear()
    OLED.write_string_new_line("Last 3:")
    for entry in log[-3:]:
        OLED.write_string_new_line(entry)
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)

def on_forever():
    OLED.clear()
    OLED.write_string_new_line("Swipe your card")
    card = MFRC522.get_id()
    name = who(card)
    OLED.clear()
    if name != "":
        add_to_log("IN " + name)
        OLED.write_string_new_line("Welcome, " + name + "!")
        music.play_tone(1047, 200)
    else:
        add_to_log("DENIED " + str(card))
        OLED.write_string_new_line("ACCESS DENIED")
        music.play_tone(131, 600)
    basic.pause(2000)
basic.forever(on_forever)
```

- Two **lists** that line up: `cards[0]` belongs to `names[0]`, `cards[1]` to `names[1]`.
- `who()` looks through the list, one card at a time. Found it? It **returns** the name straight away. Got to the end without finding it? It returns `""`: nobody.
- Try a card that isn't in the list: **ACCESS DENIED**, and the log keeps its number.
- Touch the **logo** (the gold face on the front) to see the last three entries. `log[-3:]` means "the last three": negative numbers count from the end of the list.
- Click **Show data** (**Device**, with the cable in) to watch the whole log arrive as people swipe.
- The micro:bit has no real clock: `running_time()` counts from when it was switched on. Real systems use a proper clock, with the date.

---

Done? Go back to the tab with [Week 4's page](../week_4.md) for the next one: [add a burglar alarm](w4_burglar_alarm.md).
