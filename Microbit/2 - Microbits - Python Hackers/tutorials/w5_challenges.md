# Week 5 · micro:bits: Python Hackers
## Change it, and challenges: more spying, more codes
Start with a quick change, then pick a challenge: they get harder as you go down. The Python editor: https://python.microbit.org/

![Alice sends Bob a scrambled message, and Eve hears only scramble. Several of these make the scrambling harder to crack.](../ideas/alice_bob_eve.png)

- Change the fob's secret word, and see how quickly the spy has it.
- Make the door show who opened it, and when, in a log (Week 4's `add_to_log`).
- Send your own scrambled messages (29 letters at most, in CAPITALS).
- Change the key to 13. What's special about 13? (Hint: scramble it twice.)

### Challenges
They get harder as you go down.
1. **Lock out the spy:** three wrong messages in a row, and the door ignores everything for 30 seconds, like your safe last week.
2. **Spot the attack:** if the door hears more than 5 messages in 10 seconds, someone's probably trying codes. Sound an alarm, and log it.
3. **A secret formula:** the fob and the door both know a secret number. Instead of counting 1, 2, 3, the code is `(count * secret) % 1000`. Can the spy still guess the next code? (Try it: can you work out the secret from a few codes?)
4. **Challenge and answer:** the door sends a random number, and the fob must answer with `(number * secret) % 1000` within 2 seconds. A recording is no use, because the door asks a different question every time. (Contactless bank cards do something like this.)
5. **Crack it by counting:** count each letter in a scrambled message (a list of 26 counts), find the most common, and work out the key from it, without trying all 25.
6. **A keyword code:** shift each letter by a **different** amount, from a keyword: with the keyword `KEY`, shift by 10, 4, 24, 10, 4, 24… (Hint: `keyword[i % len(keyword)]`.) Does counting letters still crack it?
7. **A one-time pad:** a different shift for **every** letter, from a list of random numbers that only Alice and Bob have, used once and thrown away. It's the only code that can **never** be cracked, if it's done right. Spies used them. Why can't counting letters crack it?

### More to try
Still going? Pick any of these: they're not in order.
- **Key exchange, then talk:** after the key exchange, set `shift` to the key, and send scrambled messages with it. Nobody ever said the key out loud.
- **Eve cracks the key exchange:** Eve heard Alice's mixed number. Try every secret from 1 to 22 with `mix(5, secret)` until one matches. Why doesn't this work on real keys?
- **A password checker:** a function that takes a password and says "too short" (under 8 letters), "OK", or "strong" (three words or more: count the spaces).
- **How far does it reach?** Walk away from the door with the key fob (stay in the room, or ask an assistant), and find out where it stops working. Is a weaker fob safer? Why?
- **Signal strength:** `details = radio.receive_full()` gives back each message with how strong it was, like Blocks to Python's treasure hunt detector: `message, strength, time = details` (strength from about −98, far, to −42, close; the message is bytes, so `str(message[3:], "utf8")` turns it into text). Make the door only open if the fob is close.
- **A secret message hunt:** hide a scrambled clue on the screen of a micro:bit somewhere in the room (ask an assistant where's OK). Another pair has to find it and crack it.
- **Write your own phish:** make up a phishing message for a made-up company, with three signs hidden in it. Can your partner spot all three?

---

Back to [Week 5's page](../week_5.md).
