# Week 5 · micro:bits: Python Hackers
## End-to-end encryption, and the paint trick
The Python editor: https://python.microbit.org/

![Without end-to-end encryption, the company's servers in the middle can read MEET AT 4. With it, they only see scramble: x7#Qp!9&. Only Alice's and Bob's phones can read it.](../ideas/end_to_end.png)

When you send a message on WhatsApp, it doesn't fly straight to your friend: it goes through the company's computers (their **servers**) on the way. **End-to-end encryption** means the message is scrambled on Alice's phone, and only unscrambled on Bob's. The servers in the middle pass it on, but only ever see scramble. Eve can't read it, even if Eve **is** the company, or a hacker who's broken into its servers.

Not everything works like this. Ordinary text messages and most emails can be read by the companies that carry them. The padlock in your browser scrambles things between you and the website, but the website itself can read them.

Real encryption uses maths with so many possible keys that every computer in the world together couldn't try them all. **But there's a puzzle.** Alice and Bob need the **same key**. If Alice sends Bob the key by radio, Eve hears that too. How can they agree a secret when everything they say can be heard?

### Agree a key while Eve listens
**The paint trick:**
1. Alice and Bob agree a colour out loud: **yellow**. Eve hears it.
2. Alice secretly mixes in her own colour (**red**), and sends Bob the **orange**. Bob secretly mixes in **blue**, and sends Alice the **green**. Eve sees orange and green go past.
3. Alice adds her red to Bob's green. Bob adds his blue to Alice's orange. **Both get the same brown!** That's their key.
4. Eve has yellow, orange and green, but she can't **unmix** paint to find the red or the blue, so she can't make the brown.

![The paint trick: everyone knows yellow. Alice adds her secret red to make orange, Bob adds his secret blue to make green, and they swap. Alice adds red to Bob's green, Bob adds blue to Alice's orange, and both get the same brown. Eve saw yellow, orange and green, but can't unmix paint.](../ideas/paint.png)

Real end-to-end encryption does this with maths that's easy one way and very hard to undo, like mixing paint. (It's called a **Diffie-Hellman key exchange**, after two of the people who invented it in 1976.)

**Try it with numbers.** Alice and Bob both run this (from [the starter](../drivers/hackers.hex)), each with a **different** secret number between 2 and 20, and don't tell anyone:

```python
from microbit import *
import radio

radio.on()
radio.config(group=7)
my_secret = 6

def mix(number, secret):
    result = 1
    for i in range(secret):
        result = (result * number) % 23
    return result

while True:
    if button_a.was_pressed():
        radio.send("mix " + str(mix(5, my_secret)))
    message = radio.receive()
    if message and message.startswith("mix "):
        value = int(message[4:])
        display.scroll(mix(value, my_secret))
```

Both press **A**. Each micro:bit shows a number: **the same number on both**, though neither ever sent it! That's the key. Eve (printing every message she hears) sees only the two mixed numbers.
- `message[4:]` is the message from its 5th letter on: the number after `mix `. `int()` turns that text back into a number you can do maths with.
- `5` and `23` are the yellow paint: everyone knows them. `my_secret` is your own colour. `mix` is the mixing.
- **Can Eve crack it?** With numbers this small, yes: there are only 22 possible secrets, so she can try them all ([More to try](w5_challenges.md#more-to-try)). Real keys use numbers hundreds of digits long.
- **Put it together:** use the key as your Caesar shift ([More to try](w5_challenges.md#more-to-try)). Now Alice and Bob never said the key out loud.

---

Done? Go back to the tab with [Week 5's page](../week_5.md) for the next one: [spot the phish](w5_phishing.md).
