# Week 4 · micro:bits: Blocks to Python
## A double cipher, and spy radio
Alice and Bob shared a **codebook** (the numbered list of secret phrases) before their missions, and Eve couldn't make sense of the numbers she heard. Now the codebook has been **stolen**: Eve has a copy, so she can look up every number Alice sends to Bob. A new codebook is no good: she'd only steal that too. Real spies plan for that. They scramble the numbers with a secret **key** before sending them: that's a **cipher**. Then the clever part, a **double cipher**: a second, fake key that turns the same message into a different one, with the wrong place and the wrong time. If you're caught, that's the key you give up. MakeCode: https://makecode.microbit.org/

![Eve has stolen the codebook, so Alice and Bob add a secret key, 3. Alice's message is numbers 2, 8, 9: she adds 3 to each and sends 5, 11, 12. Bob takes 3 away and reads "Meet at the library", "Tonight", "Trust nobody". Eve hears 5, 11, 12. First she looks those numbers up as they are, in her stolen codebook: "Run!", undefined, undefined (there's no number 11 or 12). Then she guesses a key, 5: "Yes", "All clear", "Help!". Nonsense.](../ideas/cipher_key.png)

**You need:** your Python program from [a whole message](w4_secret_message.md), on both micro:bits. Do every step together: one types, one checks, then swap.

### Step 1: a secret key
The key is a number only you two know. Before a number's sent, **add** the key. When it arrives, **take it away** again. It's called a **Caesar cipher**, after Julius Caesar, who led the armies of ancient Rome and then ruled it, over 2,000 years ago. He wrote his secret orders to his generals with every letter moved 3 along the alphabet, so anyone who caught the messenger couldn't read them. You're moving every number 3 along the codebook.

1. Under your `message`, add the key:

   ```python
   KEY = 3
   ```

2. Change the **three** lines that send or receive, so they use the key:
   - in `on_button_pressed_b`: `radio.send_number(code + KEY)`
   - in `on_button_pressed_ab`: `radio.send_number(secret + KEY)`
   - in `on_received_number`: `basic.show_string(codebook[receivedNumber - KEY])`
3. [Download it](../week_4.md#download-it-to-your-microbit) to **both** micro:bits, and send your message (**A+B**).

**Did it work?** The message arrives just as it did before. So what changed? What's on the **radio**. Here's `message = [2, 8, 9]` with the key 3:

| Alice wants to say | Its number | Add the key: on the radio | Bob takes the key away | And reads |
|---|---|---|---|---|
| "Meet at the library" | 2 | **5** | 2 | "Meet at the library" |
| "Tonight" | 8 | **11** | 8 | "Tonight" |
| "Trust nobody" | 9 | **12** | 9 | "Trust nobody" |

The key goes on, and comes off again. Alice and Bob both have it, so for them nothing looks different. For Eve, everything is: she hears 5, 11, 12.

**Why is KEY in capitals?** It's a number that's set once and never changes while the program runs. Programmers write those in capitals, so everyone can see they're special.

### Step 2: Eve guesses
Eve has your stolen codebook, and hears **5, 11, 12** on the radio. First she just looks those numbers up. That used to work! Then she works out there must be a key, so she guesses one, takes it away from each number, and looks the answers up:

| Eve's guess | She takes it away | And looks it up |
|---|---|---|
| No key: the numbers as they are | 5, 11, 12 | "Run!", `undefined`, `undefined` |
| Key 5 | 0, 6, 7 | "Yes", "All clear", "Help!" |

Nonsense, both times: nothing about a library, and nothing about tonight.

**What's `undefined`?** The codebook stops at number 9, so there's nothing at 11 or 12. (Added two phrases of your own? Then yours stops at 11.) `undefined` is the micro:bit saying "there's nothing there". Programmers have invented a lot of ways to say that something's missing or has gone wrong: `undefined`, `None`, `null`, a blank, -1, a red error message... You'll meet more of them, and learn to catch them, in the club's Python course.

1. **Be Eve:** on **one** micro:bit only, change `KEY` to 5 and download it. **Predict first:** what will it make of your message? (Yours might not match the table: it depends on your message.)
2. Send the message, and see. Then try key 0: that's Eve with no key at all.
3. Put the key back to 3, so both match again.

**Now flip to Blocks.** Find the key. How many blocks would you have to change, to change it? And in Python?

**Think Eve has worked out your key?** Agree a new one, and you're safe again. The codebook can stay as it is: it's the key that's the secret now.

**But Eve isn't beaten yet.** Two problems:
- **There are only a few keys.** Keep guessing, and sooner or later she tries 3. And she'll know it's right: it's the only guess that makes sense.
- **Nonsense looks like a secret.** A spy caught sending nonsense gets asked: what's the key?

### Step 3: the double cipher
Then **Alice gets caught**, and Eve demands the key. Spies have an answer to that, and to Eve's guessing. They keep a second, **fake** key, which turns the very same numbers into a **different message that makes just as much sense**: the wrong place, the wrong time. Now when Eve tries every key she finds **two** real-looking messages, and can't tell which is true. And if she catches Alice, Alice has a key she can give up: Eve turns up at the park tomorrow, while Alice and Bob meet at the library tonight.

The trick is the **order** of the codebook. The real phrases are numbers 5 to 9. Each one has a fake twin, exactly 5 places before it:

| The fake | | The real one | |
|---|---|---|---|
| 0 | "Meet at the park" | 5 | "Meet at the library" |
| 1 | "Meet at the shops" | 6 | "Meet at the gate" |
| 2 | "At noon" | 7 | "At midnight" |
| 3 | "Tomorrow" | 8 | "Tonight" |
| 4 | "Bring a friend" | 9 | "Come alone" |

1. Change your codebook to this, on both micro:bits, and change the message. (You're retyping a whole list: try doing *that* in Blocks.) Here's the whole program now:

```python
codebook = ["Meet at the park", "Meet at the shops", "At noon",
            "Tomorrow", "Bring a friend",
            "Meet at the library", "Meet at the gate", "At midnight",
            "Tonight", "Come alone"]
message = [5, 8, 9]
KEY = 3
code = 0
radio.set_group(1)

def on_button_pressed_a():
    global code
    code += 1
    if code >= len(codebook):
        code = 0
    basic.show_number(code)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    radio.send_number(code + KEY)
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_button_pressed_ab():
    for secret in message:
        radio.send_number(secret + KEY)
        basic.pause(200)
input.on_button_pressed(Button.AB, on_button_pressed_ab)

def on_received_number(receivedNumber):
    basic.show_string(codebook[receivedNumber - KEY])
radio.on_received_number(on_received_number)
```

2. Send the message (**A+B**): "Meet at the library", "Tonight", "Come alone". That's the real key at work.
3. **Your fake key is your real key add 5:** here, 3 + 5 = **8**. (Why 5? Every fake phrase is 5 places before its real one.)
4. **Predict first:** on the **receiving** micro:bit only, change `KEY` to 8 and download it. Send the very same message again. What arrives?

![A double cipher. The numbers 8, 11, 12 go over the radio. Read with the real key, take away 3, they are 5, 8, 9: "Meet at the library", "Tonight", "Come alone". Read with the fake key, take away 8, they are 0, 3, 4: "Meet at the park", "Tomorrow", "Bring a friend".](../ideas/double_cipher.png)

| The message | What's on the radio (add 3) | Real key: take away 3 | Fake key: take away 8 |
|---|---|---|---|
| 5 | 8 | 5: "Meet at the library" | 0: "Meet at the park" |
| 8 | 11 | 8: "Tonight" | 3: "Tomorrow" |
| 9 | 12 | 9: "Come alone" | 4: "Bring a friend" |

The same three numbers on the radio, and two messages that both make sense. Anyone who makes you hand over a key gets the fake one.

5. Put the receiving micro:bit's key back to 3. Then pick your **own** real key (1 to 9), work out its fake key, and write your own message from the real phrases (numbers 5 to 9): **a place, then a time, then who comes**. Don't let anyone else see.

### Step 4: spy radio
Now the real thing. Join up with **another pair**, and ask an assistant for a radio group number for the four of you. **Only listen in on a pair who've agreed to it:** spies with permission.

1. **Both pairs** change `radio.set_group` to the shared number, and keep the **same codebook**: the one on this page, in this order. (It's been stolen, remember: everybody has it.)
2. **The senders** are Alice and Bob: their own secret `KEY` and `message` on both their micro:bits.
3. **The listeners** are both Eve: they start a **New Project** for one of their micro:bits. It shows every number it hears:

   ```python
   radio.set_group(1)

   def on_received_number(receivedNumber):
       basic.show_number(receivedNumber)
   radio.on_received_number(on_received_number)
   ```

4. The senders send their message (**A+B**). The listeners write down the numbers they hear.
5. **Caught!** The listeners capture a sender, and demand the key. The sender gives up the **fake** one, looking as sorry as they can. The listeners take it away from each number, and look the answers up in the codebook. A message that makes sense! Do they believe it?
6. **Crack it properly:** try key 1 on every number, then key 2, then 3... Most keys give a muddle: two times and no place, or `undefined`. But **two** keys give a proper message: a place, then a time, then who comes. Which one is real? How could you ever tell?
7. **Swap:** the listeners become the senders.

**No other pair free?** One of you is the spy and one the listener: the listener mustn't see the `KEY` line.

**Talk about it:** if you found two messages that both made sense, how would you decide which was real? (Trying every key until one works is called **brute force**.)

### Change it
- **Let the micro:bit crack it:** on the listeners' other micro:bit, in a New Project, type the `codebook`, then the numbers you heard as a list, `heard = [8, 11, 12]`. Then a loop inside a loop tries every key for you. For each key it shows the key, then the message that key would make:

  ```python
  def on_button_pressed_a():
      for key in range(10):
          basic.show_number(key)
          for secret in heard:
              basic.show_string(codebook[secret - key])
  input.on_button_pressed(Button.A, on_button_pressed_a)
  ```

- **[Caesar's own cipher, with letters](w4_caesar.md):** scramble any words you like, not just the phrases in the codebook. And a puzzle: words that hide other words.
- **A bigger key:** nothing says the key has to be under 10. Does a key of 1000 still work? Is it harder to crack by hand? And for the micro:bit?
- **A key that changes:** add 1 to `KEY` after every message, on both micro:bits. Now yesterday's key is no use to anyone.
- **Three messages in one:** a codebook of 15 phrases, in three lots of five: two fake twins for every real phrase. What are the two fake keys?
- **Agree a codebook of your own** with your partner: your own phrases, in an order only you know. Now the listeners have nothing to look the numbers up in.

---

Done? Go back to the tab with [Week 4's page](../week_4.md) for what's next.
