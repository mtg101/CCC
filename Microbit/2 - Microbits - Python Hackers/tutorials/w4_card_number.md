# Week 4 · micro:bits: Python Hackers
## What's my card's number?
The Python editor: https://python.microbit.org/

**You need:** a [card reader, with its card and key fob](../BOM.md#6-the-card-reader), and [jumper wires](../BOM.md#1-the-board-and-wires). Each part links to where to buy one, to build it at home.

![The card reader and the screen: the reader's eight pins in f3 to f10, wired to pins 16, 13, 15 and 14, and to the plus and minus lines. The screen and power lines are as last week.](../diagrams/rfid_oled.png)

Office doors, hotel rooms, bus passes and contactless bank cards all work the same way: a **card reader** sends out radio waves, and a tiny chip in the card wakes up and answers with its number.

1. **Build:** take last week's infrared parts out. The screen and the power lines stay, like last week (**3V** → the top **+ line**, **0V** → the top **− line**, the screen powered from the lines, pins **19** → **j26** and **20** → **j27**).
2. **The card reader:** push its eight pins into **f3** to **f10**. **Read the labels on its pins:** the order here is SDA, SCK, MOSI, MISO, IRQ, GND, RST, 3.3V. If yours is different, follow the labels.

   ![Step 1 of 2: the screen and power lines as last week, and the card reader's eight pins in f3 to f10, standing up (SDA, SCK, MOSI, MISO, IRQ, GND, RST, 3.3V).](../diagrams/rfid_oled_step1.png)

3. Pin **16** → **j3** (SDA), pin **13** → **j4** (SCK), pin **15** → **j5** (MOSI), pin **14** → **j6** (MISO), **j8** (GND) → the **− line**, and the **+ line** → **j10** (3.3V). Nothing on IRQ or RST.

   ![Step 2 of 2: pin 16 to j3, pin 13 to j4, pin 15 to j5, pin 14 to j6, j8 to the minus line, and the plus line to j10. IRQ and RST aren't used. The earlier wires are faded.](../diagrams/rfid_oled_step2.png)

4. **Code:** open [the starter](../drivers/hackers.hex) again (**Open...**, `hackers.hex`, **Confirm**). This week's driver is `cards`: it sends the reader commands down four wires ("is a card there?", then "what's your number?") and checks the answer arrived whole. Then:

```python
from microbit import *
import music
import oled
import cards

while True:
    oled.clear()
    oled.text("Swipe a card...", 0, 0)
    oled.show()
    card = cards.read()
    if card:
        oled.clear()
        oled.text("Card: " + str(card), 0, 0)
        oled.show()
        music.pitch(988, 100, pin=None)
        sleep(2000)
    sleep(100)
```

5. [Send it](../week_4.md#send-it-to-your-microbit), and hold a card or key fob flat against the reader. Its number appears! **Write down the number of every card and fob in your kit,** on paper: you need them next.

- `cards.read()` asks the reader once: it gives back the number of the card on it, or `None` if there isn't one. So the loop keeps asking, ten times a second.
- Every card has its own number, set when it was made: no two the same. That number is the key, so anyone who copies it gets in. It's why you never post a photo of a bank card, a door pass, a ticket's barcode or a house key online: the photo is enough to copy them.
- **Nothing happens?** Leave the cable in and click **Show serial**. **No card reader found** means the micro:bit can't hear it: check its wires against its labels.

---

Done? Go back to the tab with [Week 4's page](../week_4.md) for the next one: when your teacher calls everyone, [a real lock picked](w4_lock_picking.md) on the big TV, then this week's big project, [a door with an audit trail](w4_audit_trail.md).
