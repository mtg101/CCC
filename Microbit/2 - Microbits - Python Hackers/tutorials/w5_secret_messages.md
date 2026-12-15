# Week 5 · micro:bits: Python Hackers
## Secret messages, and crack them
MakeCode: https://makecode.microbit.org/

![Alice and Bob both know the key, shift 3. Alice's MEET AT THE DOOR goes over the radio as PHHW DW WKH GRRU, and Bob turns it back. Eve hears only PHHW DW WKH GRRU.](../ideas/alice_bob_eve.png)

Now **Alice** wants to send **Bob** a message, and **Eve** the spy is listening. Messages Eve can hear need **scrambling** (**encryption**), so only someone with the secret **key** can read them. Julius Caesar did it 2,000 years ago: move every letter along the alphabet by 3, so A becomes D. Start a new project with this function:

```python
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

basic.show_string(caesar("ADA", 3))
```

- `ord()` turns a letter into its number (A is 65, B is 66…), and `chr()` turns a number back into a letter. `% 26` wraps round: one after Z is A again.
- Anything that isn't a capital letter (a space, a !) stays as it is.

Then add this, with your team's radio group:

```python
radio.set_group(7)
OLED.init(128, 64)
shift = 3

def on_button_pressed_a():
    radio.send_string(caesar("MEET AT THE DOOR", shift))
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_received_string(receivedString):
    OLED.clear()
    OLED.write_string_new_line("Heard: " + receivedString)
    OLED.write_string_new_line("Means: " + caesar(receivedString, 26 - shift))
radio.on_received_string(on_received_string)
```

- Alice presses **A**. Bob's screen shows what went over the radio (`PHHW DW WKH GRRU`), and what it means.
- **To unscramble,** move it along by 26 − 3 = **23**: once round the alphabet, less 3.
- **Eve** changes `shift` to 0 (she doesn't know the key). What does she see?

### Be Eve, and crack it
There are only 25 ways to shift, so Eve lets the micro:bit try them all. Put this in Eve's `on_received_string`:

```python
    for s in range(1, 26):
        serial.write_line(str(s) + ": " + caesar(receivedString, s))
```

Click **Show data** (**Device**, with the cable in), and look down the list for real words. Found it? 26 minus that number was Alice's key. **Brute force**, like the safe in Week 4!

**A cleverer way: count the letters.** In English, **E** is the most common letter. So in a long scrambled message, the most common letter is probably E, moved along. If it's **H**, the key's 3. Codebreakers have cracked codes like this for over a thousand years. (In short messages it doesn't always work: [Challenge 5](w5_challenges.md#challenges).)

---

Done? Go back to the tab with [Week 5's page](../week_5.md) for the next one: [end-to-end encryption](w5_key_exchange.md).
