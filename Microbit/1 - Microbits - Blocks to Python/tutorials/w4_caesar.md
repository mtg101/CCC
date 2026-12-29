# Week 4 · micro:bits: Blocks to Python
## Caesar's own cipher, with letters
Your codebook can only say the phrases that are in it. Julius Caesar's cipher (he led the armies of ancient Rome, over 2,000 years ago, and sent his secret orders this way) scrambles **any** words, one letter at a time: with the key 3, every A becomes D, every B becomes E, and so on along the alphabet. Both of you in **Python**, in MakeCode: https://makecode.microbit.org/ · Stuck on a name? The [cheat sheet](../cheatsheet.md).

![Caesar's cipher with the key 3: the alphabet written out twice, the second one moved 3 along, so A becomes D, B becomes E, and at the end X, Y and Z wrap round to A, B and C. RIVER becomes ULYHU.](../ideas/caesar_shift.png)

**The alphabet is a codebook too:** a list of 26 letters, numbered from 0. A is 0, B is 1, C is 2... Z is 25. So the cipher is the one you know: find the letter's number, add the key, and look up the letter with the new number.

### Step 1: scramble and send
Start a **New Project**, switch to **Python**, and type this, with your pair's group number. In the simulator, press **A**: the second micro:bit unscrambles the message and scrolls it.

```python
alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
KEY = 3
radio.set_group(1)

def shift(text: str, key: number):
    result = ""
    for letter in text:
        place = alphabet.index_of(letter)
        if place < 0:
            result += letter
        else:
            result += alphabet.char_at((place + key) % 26)
    return result

def on_button_pressed_a():
    radio.send_string(shift("MEET AT THE RIVER", KEY))
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_received_string(receivedString):
    basic.show_string(shift(receivedString, 26 - KEY))
radio.on_received_string(on_received_string)
```

**Reading it:**
- `shift` is a function you've made, with two things in its brackets: the words to scramble, and the key.
- `for letter in text:` takes each letter in turn, like the loop through your message. `alphabet.index_of(letter)` is the letter's number in the alphabet, and `alphabet.char_at(...)` is the letter with a number.
- `% 26` wraps round the end: Z is 25, and 25 + 3 is 28, which isn't a letter. `28 % 26` is 2, so Z becomes C.
- `if place < 0:` is for things that aren't in the alphabet, like spaces: they're left as they are.
- To unscramble, shift by `26 - KEY`: 3 forwards then 23 more is 26, all the way round to where you started.

**Capital letters only**, and no more than 19 letters and spaces: that's the most a radio message holds.

### Step 2: see what a spy sees
Add a second way to receive: on **B**, show what last arrived **without** unscrambling it. You'll need a variable that remembers it. Or just change one micro:bit's `KEY` and see what it makes of the message.

**Talk about it:** there are only 25 keys. How long would it take to try them all? (That's why nobody's used Caesar's cipher for real secrets for hundreds of years.)

### A puzzle: words that hide words
Your double cipher gave two messages from the same numbers. With letters that's much harder, but a few words are magic: shift them, and you get **another real word**.

| Word | Shift it by | And it's |
|---|---|---|
| COLD | 3 | FROG |
| ICE | 2 | KEG |
| PECAN | 4 | TIGER |
| CHEER | 7 | JOLLY |
| RIVER | 9 | ARENA |
| SLEEP | 9 | BUNNY |
| LATTE | 20 | FUNNY |

So send just the word `"RIVER"`. With your real key, your partner reads RIVER. The **fake key** is your key take away the word's number (if that's below 0, add 26): for RIVER with key 3, 3 take away 9 is -6, add 26 is **20**. Put `KEY = 20` on the receiving micro:bit, and it reads ARENA. "We're meeting at the arena. Honest."

Can you find a magic word of your own? Change the **A** button to show `shift("CAT", 1)`, then 2, then 3... Tired of that? You know a better way: a loop. `for key in range(1, 26):` with the show line pushed in under it, using `key` where the number was. Then try a list of words.

---

Done? Go back to the tab with [Week 4's page](../week_4.md) for what's next.
