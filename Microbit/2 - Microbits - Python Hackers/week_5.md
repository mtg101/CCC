# micro:bits: Python Hackers
## Week 5: Radio Spies and Secret Codes
Week 5 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-hack-5](https://mtg101.github.io/CCC/mb-hack-5)** ([TV version](https://mtg101.github.io/CCC/mb-hack-5/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

**Asking for help?** Say what you're trying to do and what happens instead, like "our key fob opens the door, but when the spy replays it nothing happens", not just "it's broken".

Car key fobs, garage doors, wireless doorbells and contactless cards all send radio messages. But radio is like shouting across a room: **anyone** nearby can hear. In Week 3 you recorded a remote control's code and played it back. Radio's the same, but it goes through walls. Today your team builds a radio door, then spies on it, breaks in, and makes it harder to break. Then: how to send messages the spy can hear, but can't read.

**Your team:** an assistant puts you in a team of **3 pairs** (or 2 pairs and a spare micro:bit), and gives your team a **radio group** number. Only micro:bits in the same group hear each other, so use yours and nobody else's.

**The rule:** only spy on, and break into, **your own team's** door. Spying on other people's messages without permission is against the law.

### Start here: a message on their screen
![Wiring diagram: the micro:bit in the Kitronik breakout. 0V to j24 (the screen's GND), 3V to j25 (VCC), pin 19 to j26 (SCL) and pin 20 to j27 (SDA). The screen's pins are in f24 to f27, with the screen lying over the bottom half of the breadboard.](diagrams/oled.png)

1. **Build:** just the screen, like Week 2.
2. **Code:** every pair types this, with **your team's** group number in `set_group`, and your own names in the message:

```python
radio.set_group(7)
OLED.init(128, 64)

def on_button_pressed_a():
    radio.send_string("Hi from Ada!")
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_received_string(receivedString):
    OLED.write_string_new_line(receivedString)
    music.play_tone(880, 100)
radio.on_received_string(on_received_string)
```

3. [Download it](#download-it-to-your-microbit), and press **A**: your message pops up on **every other** screen in your team, with a beep!

- **Keep messages short:** 19 letters at most. Longer ones get cut off.
- `on_received_string` is a function that the radio **calls for you** whenever a message arrives, with the message inside `receivedString`.
- **Now the trick:** change your message to `"Hi from"` and someone **else's** name. Does the screen know it wasn't them? Hold that thought.

### Then: a radio door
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

### Then: spy, and break in
**The spy** shows every message it hears, remembers the last one, and **B** sends it again:

![A replay attack: the key fob sends open swordfish to the door. Eve, the spy, hears it and copies it, then sends the same message herself, and the door opens.](ideas/replay_attack.png)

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

### Then: a secret word
Fix the door: it only opens for a secret word. Change the fob to send `"open swordfish"` (or your own secret, 19 letters at most), and the door to check for it:

```python
    if receivedString == "open swordfish":
```

Now try the spy again. Did the secret word help? (The spy heard the secret word too, and replays it all the same.) **A secret that's shouted across the room isn't a secret.**

### Then: a rolling code
Car key fobs beat replay attacks with a **rolling code**: every press sends a **different** message, and the car never accepts the same one twice. The fob counts its presses:

![A rolling code: the key fob sends open1, open2, open3, a new message each press, and the door remembers the last one. When Eve replays open2, the door says no: it's been used already.](ideas/rolling_code.png)

```python
radio.set_group(7)
count = 0

def on_button_pressed_a():
    global count
    count = count + 1
    radio.send_string("open" + str(count))
input.on_button_pressed(Button.A, on_button_pressed_a)
```

The door remembers the last number it accepted, and only opens for a **higher** one (up to 5 higher, in case the fob was pressed while out of range):

```python
last = 0

def on_received_string(receivedString):
    global last
    for i in range(1, 6):
        if receivedString == "open" + str(last + i):
            last = last + i
            open_door()
            return
radio.on_received_string(on_received_string)
```

Now the spy replays `open3`, and the door's already had `open3`: nothing happens. Replay attack beaten! But:
- **Look at the pattern** the spy's heard: `open1`, `open2`, `open3`… Can the spy guess the next one? Try it: change the spy's code to send `"open" + str(...)`. **A code anyone can guess isn't much better.** Real fobs make the next code with a secret formula, so it looks random (Challenge 3).
- **Unplug the door, and plug it back in.** What's `last` now? Can the spy replay an old code again? Real doors keep their number safe when the power goes off.

### Then: secret messages
Now **Alice** wants to send **Bob** a message, and **Eve** the spy is listening. Messages Eve can hear need **scrambling** (**encryption**), so only someone with the secret **key** can read them. Julius Caesar did it 2,000 years ago: move every letter along the alphabet by 3, so A becomes D. Start a new project with this function:

![Alice and Bob both know the key, shift 3. Alice's MEET AT THE DOOR goes over the radio as PHHW DW WKH GRRU, and Bob turns it back. Eve hears only PHHW DW WKH GRRU.](ideas/alice_bob_eve.png)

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

### Then: be Eve, and crack it
There are only 25 ways to shift, so Eve lets the micro:bit try them all. Put this in Eve's `on_received_string`:

```python
    for s in range(1, 26):
        serial.write_line(str(s) + ": " + caesar(receivedString, s))
```

Click **Show data** (**Device**, with the cable in), and look down the list for real words. Found it? 26 minus that number was Alice's key. **Brute force**, like the safe in Week 4!

**A cleverer way: count the letters.** In English, **E** is the most common letter. So in a long scrambled message, the most common letter is probably E, moved along. If it's **H**, the key's 3. Codebreakers have cracked codes like this for over a thousand years. (In short messages it doesn't always work: Challenge 5.)

### Then: end-to-end encryption
When you send a message on WhatsApp, it doesn't fly straight to your friend: it goes through the company's computers (their **servers**) on the way. **End-to-end encryption** means the message is scrambled on Alice's phone, and only unscrambled on Bob's. The servers in the middle pass it on, but only ever see scramble. Eve can't read it, even if Eve **is** the company, or a hacker who's broken into its servers.

![Without end-to-end encryption, the company's servers in the middle can read MEET AT 4. With it, they only see scramble: x7#Qp!9&. Only Alice's and Bob's phones can read it.](ideas/end_to_end.png)

Not everything works like this. Ordinary text messages and most emails can be read by the companies that carry them. The padlock in your browser scrambles things between you and the website, but the website itself can read them.

Real encryption uses maths with so many possible keys that every computer in the world together couldn't try them all. **But there's a puzzle.** Alice and Bob need the **same key**. If Alice sends Bob the key by radio, Eve hears that too. How can they agree a secret when everything they say can be heard?

### Then: agree a key while Eve listens
**The paint trick:**
1. Alice and Bob agree a colour out loud: **yellow**. Eve hears it.
2. Alice secretly mixes in her own colour (**red**), and sends Bob the **orange**. Bob secretly mixes in **blue**, and sends Alice the **green**. Eve sees orange and green go past.
3. Alice adds her red to Bob's green. Bob adds his blue to Alice's orange. **Both get the same brown!** That's their key.
4. Eve has yellow, orange and green, but she can't **unmix** paint to find the red or the blue, so she can't make the brown.

![The paint trick: everyone knows yellow. Alice adds her secret red to make orange, Bob adds his secret blue to make green, and they swap. Alice adds red to Bob's green, Bob adds blue to Alice's orange, and both get the same brown. Eve saw yellow, orange and green, but can't unmix paint.](ideas/paint.png)

Real end-to-end encryption does this with maths that's easy one way and very hard to undo, like mixing paint. (It's called a **Diffie-Hellman key exchange**, after two of the people who invented it in 1976.)

**Try it with numbers.** Alice and Bob both run this (a new project), each with a **different** secret number between 2 and 20, and don't tell anyone:

```python
radio.set_group(7)
my_secret = 6

def mix(number, secret):
    result = 1
    for i in range(secret):
        result = (result * number) % 23
    return result

def on_button_pressed_a():
    radio.send_value("mix", mix(5, my_secret))
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_received_value(name, value):
    if name == "mix":
        basic.show_number(mix(value, my_secret))
radio.on_received_value(on_received_value)
```

Both press **A**. Each micro:bit shows a number: **the same number on both**, though neither ever sent it! That's the key. Eve (with `on_received_value` showing what she hears) sees only the two mixed numbers.
- `5` and `23` are the yellow paint: everyone knows them. `my_secret` is your own colour. `mix` is the mixing.
- **Can Eve crack it?** With numbers this small, yes: there are only 22 possible secrets, so she can try them all (More to try). Real keys use numbers hundreds of digits long.
- **Put it together:** use the key as your Caesar shift (More to try). Now Alice and Bob never said the key out loud.

### Spot the phish
The Start here step showed it: a message can say it's from anyone. Crooks do it with emails, texts and game chats, pretending to be a bank, a delivery company or someone you know, to trick you into clicking a link, giving away a password, or sending money. That's called **phishing** (like fishing: they're hoping you'll bite).

Which of these are phishing, and how can you tell? (The companies are made up.)
1. **ParcelZoom:** "We couldn't deliver your parcel. Pay £1.45 within 24 hours to rebook: parcelzoom-redeliver.biz"
2. **BlockWorld:** "CONGRATULATIONS! You've won 10,000 free gems! Log in here in the next 10 minutes to claim: b1ockworld-gems.com"
3. **A new number:** "Hi Mum it's me, I dropped my phone down the loo, this is my new number. Can you send £80 for a new one? Don't call, the mic's broken"
4. **Catford Library:** "Your 2 books are due back on Saturday. Renew them in the library app or at the desk."
5. **Penny Bank:** "Unusual sign-in to your account. If this wasn't you, call the number on the back of your card."
6. **"Your teacher":** "Hi! I've lost the class list. Send me your password so I can add you to the new game."

**The signs:**
- **Hurry!** "Within 24 hours", "in the next 10 minutes". Crooks don't want you to stop and think.
- **Too good to be true:** free gems, a prize you never entered.
- **Asks for a password, money or your details.** Nobody real ever needs your password: not your teacher, not your bank, not the game.
- **A strange web address:** `b1ockworld` has a number 1, not an L. Real companies use their own address.
- **"Don't call":** they don't want you to check.

**What to do:** don't click, and don't reply. Tell a grown-up. To check, go to the app or website yourself, or ring the person on the number you **already** have, not one in the message. And for number 3: a **family password** stops it (next).

(Answers: 1, 2, 3 and 6 are phishing. 4 and 5 ask for nothing and don't hurry you, and 5 sends you to a number you already have: probably real, but check in the app if you're not sure.)

### Passwords, and a family password
A password is a key you keep in your head. Remember the maths table from Week 4?
- **Long:** three random words, like `purple tractor sandwich`. Length beats cleverness.
- **Never reuse one.** When one website gets hacked, crooks try the same email and password on every other website. One leak shouldn't unlock everything.
- **Secret:** never tell anyone your password, not even a friend, except the grown-up who looks after you.
- **A family password:** agree a secret word with your family, at home, out loud. If someone ever says "your mum sent me to pick you up", or a message says "it's Dad, I've lost my phone, send me…" (like phishing message 3), ask for the family password. A crook won't know it. (Computers can copy voices now, so a phone call that sounds like someone you know isn't proof.) Never type it into anything online, and never use it as a password.

**Tonight:** ask your family to choose a family password with you.

### Change it
- Change the fob's secret word, and see how quickly the spy has it.
- Make the door show who opened it, and when, in a log (Week 4's `add_to_log`).
- Send your own scrambled messages (19 letters at most, in CAPITALS).
- Change the key to 13. What's special about 13? (Hint: scramble it twice.)

### Challenges: more spying, more codes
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
- **Signal strength:** `radio.received_packet(RadioPacketProperty.SIGNAL_STRENGTH)` says how strong each message was. Make the door only open if the fob is close.
- **A secret message hunt:** hide a scrambled clue on the screen of a micro:bit somewhere in the room (ask an assistant where's OK). Another pair has to find it and crack it.
- **Write your own phish:** make up a phishing message for a made-up company, with three signs hidden in it. Can your partner spot all three?

### Download it to your micro:bit
1. Plug the USB cable into the micro:bit, in its slot on the breakout board.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is running on the real micro:bit, and your circuit!
4. Changed your code? Download it again.

### Before you go
- Unplug the USB cable, then put every part back in the kit box, so it's all there next week.
- **Show your family** at pickup: try the spot-the-phish messages on them, and **choose a family password** together.
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, or copy the **link** onto paper. It opens in MakeCode at home, no account needed. More: [Keeping your projects](../saving.md).

---

[← Week 4](week_4.md) · [All weeks](students.md) · [Week 6 →](week_6.md)
