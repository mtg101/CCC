# Week 5 · micro:bits: Python Hackers
## A radio door, and break in
In your team of three pairs, with your team's radio group. MakeCode: https://makecode.microbit.org/

![A replay attack: the key fob sends open swordfish to the door. Eve, the spy, hears it and copies it, then sends the same message herself, and the door opens.](../ideas/replay_attack.png)

Your team splits into three jobs. Swap jobs each time you move on down the page, so everyone does each one.
- **The door:** it opens when it hears the right message.
- **The key fob:** its owner presses **A** to open the door.
- **The spy:** listens, and tries to get in without the key. Security people always call the spy **Eve** (she eavesdrops), and the two who want to talk safely **Alice** and **Bob**.

**The door:**

```python
radio.set_group(7)
OLED.init(128, 64)

def open_door():
    OLED.clear()
    OLED.write_string_new_line("DOOR OPEN")
    basic.show_icon(IconNames.YES)
    music.play_tone(1047, 300)
    basic.pause(3000)
    OLED.clear()
    OLED.write_string_new_line("Locked")
    basic.clear_screen()

def on_received_string(receivedString):
    if receivedString == "open":
        open_door()
radio.on_received_string(on_received_string)
```

**The key fob** (no screen needed; a battery pack lets you walk about with it):

```python
radio.set_group(7)

def on_button_pressed_a():
    radio.send_string("open")
input.on_button_pressed(Button.A, on_button_pressed_a)
```

Press the fob's **A**: the door opens for 3 seconds, then locks again.

### Spy, and break in
**The spy** shows every message it hears, remembers the last one, and **B** sends it again:

```python
radio.set_group(7)
OLED.init(128, 64)
heard = ""

def on_received_string(receivedString):
    global heard
    heard = receivedString
    OLED.clear()
    OLED.write_string_new_line("Heard: " + receivedString)
radio.on_received_string(on_received_string)

def on_button_pressed_b():
    radio.send_string(heard)
    OLED.write_string_new_line("Sent it again!")
input.on_button_pressed(Button.B, on_button_pressed_b)
```

1. The key fob opens the door. The spy's screen says **Heard: open**. Now the spy knows the secret.
2. The spy presses **B**. **The door opens!** The spy never needed the key: it just recorded the key's message and played it back. This is called a **replay attack**.
3. And the door can't tell who sent it. Pretending to be someone else is called **spoofing**.

### A secret word
Fix the door: it only opens for a secret word. Change the fob to send `"open swordfish"` (or your own secret, 19 letters at most), and the door to check for it:

```python
    if receivedString == "open swordfish":
```

Now try the spy again. Did the secret word help? (The spy heard the secret word too, and replays it all the same.) **A secret that's shouted across the room isn't a secret.**

---

Done? Go back to the tab with [Week 5's page](../week_5.md) for the next one: [a rolling code](w5_rolling_code.md).
