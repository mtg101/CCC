# Week 6 · micro:bits: Python Hackers
## Change it, and challenges: better locks, better alarms, better codes
Start with a quick change, then pick a challenge: they get harder as you go down. The Python editor: https://python.microbit.org/

![Alice sends Bob a scrambled message, and Eve hears only scramble. Several of these make the scrambling harder to crack.](../../ideas/alice_bob_eve.png)

- Change the safe's code to six presses. How many codes are there now?
- Make the siren sound different: faster, higher, or a tune.
- Send your own scrambled messages (29 letters at most, in CAPITALS).
- Change the key to 13. What's special about 13? (Hint: scramble it twice.)

### Challenges
They get harder as you go down.
1. **Lock them out:** three wrong codes on the safe (or the alarm), and it locks for 30 seconds. (Hint: count the wrong tries in a variable, and a `locked` variable that makes `press` do nothing.) Now try brute force again: how long could 16 tries take?
2. **A leaky safe:** make the safe beep high each time a press is right so far, and low when it's wrong. (Hint: `secret[:len(typed)]` is the start of the secret, as long as what's been typed.) Now crack your partner's: how many presses does it take? That's how picking a lock works: it gives its secret away one pin at a time. Then **fix it**, so it only tells you at the end.
3. **Time to leave:** after the code arms the alarm, count down 10 seconds on the screen before it starts watching, so you can get out. And when it's armed, give 15 seconds after the door opens to type the code, before the siren.
4. **A log:** keep a list of everything that happens (`log.append(...)`), with the time from `running_time()`: armed, off, wrong code, which sensor went off. Touch the logo to show the last three. A real alarm's log tells you whether it was a burglar or the cat.
5. **A robot burglar:** make the micro:bit crack a safe by itself. Put the check in a function, `def opens(code):`, then try every code in a loop and count the tries. (Hint: the 16 codes are counting in binary: for each number from 0 to 15, A for every 0 and B for every 1.)

   ![All 16 codes of the four-press safe, from AAAA to BBBB. Challenge 5's robot burglar tries every one.](../../ideas/brute_force.png)

6. **Crack it by counting:** count each letter in a scrambled message (a list of 26 counts), find the most common, and work out the key from it, without trying all 25.
7. **A keyword code:** shift each letter by a **different** amount, from a keyword: with the keyword `KEY`, shift by 10, 4, 24, 10, 4, 24… (Hint: `keyword[i % len(keyword)]`.) Does counting letters still crack it?
8. **A one-time pad:** a different shift for **every** letter, from a list of random numbers that only Alice and Bob have, used once and thrown away. It's the only code that can **never** be cracked, if it's done right. Spies used them. Why can't counting letters crack it?

### More to try
Still going? Pick any of these: they're not in order.
- **A silent alarm:** no siren, just a message by radio to your partner's micro:bit, so the burglar doesn't know they've been caught. (Banks have these.)
- **Flashing lights, by radio:** real alarms flash a light outside, so the neighbours see it. Borrow a **light strip** and 3 crocodile leads from Blocks to Python's kit (ask an assistant), and clip the strip onto your **spare micro:bit**, the way [Blocks to Python does it](../../../1%20-%20Microbits%20-%20Blocks%20to%20Python/tutorials/w5_light_strip.md#clip-it-on): pin 1, 3V and GND. In the alarm, `import radio` and `radio.on()` at the top (with your own radio group), and `radio.send("ALARM")` in `watch()` while it's going off, and `radio.send("OFF")` when the code turns it off. On the spare micro:bit: `np = neopixel.NeoPixel(pin1, 30)`, and when it hears `"ALARM"`, flash red and blue (Blocks to Python's `fill`, with every number 40 or less) until it hears `"OFF"`.
- **Night mode:** at night you're asleep upstairs, so the PIR would see you walking about. A mode that only watches the door.
- **Both must agree:** an alarm that's fooled by a coat moving on a hanger is annoying. Only go off if the PIR **and** the door both see something within 10 seconds. Harder to fool, or easier?
- **Hide the code:** the safe shows each letter as you type it, so anyone looking over your shoulder sees the code. Show a dot instead.
- **A robot guard:** the robot's distance sensor as a tripwire: it sits by the door and sends your alarm a radio message when something passes.
- **Key exchange, then talk:** after [the key exchange](w6_key_exchange.md), set `shift` to the key, and send scrambled messages with it. Nobody ever said the key out loud.
- **Eve cracks the key exchange:** Eve heard Alice's mixed number. Try every secret from 1 to 22 with `mix(5, secret)` until one matches. Why doesn't this work on real keys?
- **A password checker:** a function that takes a password and says "too short" (under 8 letters), "OK", or "strong" (three words or more: count the spaces).
- **Write your own phish:** make up a phishing message for a made-up company, with three signs hidden in it. Can your partner spot all three?

---

Back to [Week 6's page](../week_6.md).
