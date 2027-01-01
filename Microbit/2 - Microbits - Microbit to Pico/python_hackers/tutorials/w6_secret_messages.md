# Week 6 · micro:bits: Python Hackers
## Secret messages, and crack them
The Python editor: https://python.microbit.org/

![Alice and Bob both know the key, shift 3. Alice's MEET AT THE DOOR goes over the radio as PHHW DW WKH GRRU, and Bob turns it back. Eve hears only PHHW DW WKH GRRU.](../../ideas/alice_bob_eve.png)

Now **Alice** wants to send **Bob** a message, and **Eve** the spy is listening. Messages Eve can hear need **scrambling** (**encryption**), so only someone with the secret **key** can read them. Julius Caesar did it 2,000 years ago: move every letter along the alphabet by 3, so A becomes D. Open [the starter](../../drivers/hackers.hex) again, and type this function:

```python
from microbit import *
import radio
import oled

def caesar(message, shift):
    result = ""
    for i in range(len(message)):
        letter = message[i]
        if letter >= "A" and letter <= "Z":
            number = (ord(letter) - 65 + shift) % 26
            result = result + chr(number + 65)
        else:
            result = result + letter
    return result

display.scroll(caesar("ADA", 3))
```

- `ord()` turns a letter into its number (A is 65, B is 66…), and `chr()` turns a number back into a letter. `% 26` wraps round: one after Z is A again.
- Anything that isn't a capital letter (a space, a !) stays as it is.

Then swap the `display.scroll` line for this, with the radio group an assistant gave your two pairs. Each of you has your own micro:bit: one of you is **Alice**, one **Bob**, and two are **Eve**, the spy. Then swap, so everyone's Eve once. The micro:bits in a breakout show messages on the screen; the spares, on their cables, show them under **Show serial**.

```python
radio.on()
radio.config(group=7)
shift = 3

while True:
    if button_a.was_pressed():
        radio.send(caesar("MEET AT THE DOOR", shift))
    message = radio.receive()
    if message:
        oled.clear()
        oled.text("Heard: " + message, 0, 0)
        oled.text("Means: " + caesar(message, 26 - shift), 0, 24)
        oled.show()
```

- Alice presses **A**. Bob's screen shows what went over the radio (`PHHW DW WKH GRRU`), and what it means.
- **To unscramble,** move it along by 26 − 3 = **23**: once round the alphabet, less 3.
- **Eve** changes `shift` to 0 (she doesn't know the key). What does she see?

### Be Eve, and crack it
There are only 25 ways to shift, so Eve lets the micro:bit try them all. Put this in Eve's loop, inside `if message:`:

```python
        for s in range(1, 26):
            print(str(s) + ": " + caesar(message, s))
```

Leave the cable in, click **Show serial**, and look down the list for real words. Found it? 26 minus that number was Alice's key. **Brute force**, like cracking the safe at the start of today!

**A cleverer way: count the letters.** In English, **E** is the most common letter. So in a long scrambled message, the most common letter is probably E, moved along. If it's **H**, the key's 3. Codebreakers have cracked codes like this for over a thousand years. (In short messages it doesn't always work: [Challenge 6](w6_challenges.md#challenges).)

---

Done? Go back to the tab with [Week 6's page](../week_6.md) for the last one: [spot the phish](w6_phishing.md). Still time? [End-to-end encryption](w6_key_exchange.md) is in More.
