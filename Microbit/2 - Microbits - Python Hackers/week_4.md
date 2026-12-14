# micro:bits: Python Hackers
## Week 4: Alarms, Locks and Safes
Week 4 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-hack-4](https://mtg101.github.io/CCC/mb-hack-4)** ([TV version](https://mtg101.github.io/CCC/mb-hack-4/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

**Asking for help?** Say what you're trying to do and what happens instead, like "my card turns the alarm on, but taking the magnet away doesn't set it off", not just "it's broken".

Last week you hacked remote controls. Now you're **white-hat hackers** for real: the people who find out how buildings, money and computers get broken into, so they can be kept safe, and who try to break in themselves (with permission!) to find the holes first. Today: crack a safe, see how a real lock is picked, then build a door with a card reader and a burglar alarm that logs everything, and find out how to fool it.

**The one rule of lock picking, and of hacking:** only ever pick a lock you own, or one the owner has said you can. Computers are the same: only ever try to break into your own, or one you've been asked to test. Breaking into anyone else's is a crime, even "just to see".

### Start here: a safe
No wiring: the micro:bit's own buttons are the keypad. The secret code is four presses of **A** and **B**:

```python
secret = "ABBA"
typed = ""

def press(letter):
    global typed
    typed = typed + letter
    basic.show_string(letter)
    basic.clear_screen()
    if len(typed) == len(secret):
        if typed == secret:
            basic.show_icon(IconNames.YES)
            music.play_tone(1047, 500)
        else:
            basic.show_icon(IconNames.NO)
            music.play_tone(131, 500)
        typed = ""
        basic.pause(1000)
        basic.clear_screen()

def on_button_pressed_a():
    press("A")
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    press("B")
input.on_button_pressed(Button.B, on_button_pressed_b)
```

[Download it](#download-it-to-your-microbit), and type **A, B, B, A**: a tick! Type anything else: a cross.

- `typed` collects the presses. When it's as long as the secret, the safe checks it, then empties `typed` for the next try.
- `len()` is how long a string is: `len("ABBA")` is 4.

### Then: crack your partner's safe
1. Each of you changes `secret` to a new four-letter code of **A**s and **B**s, without the other seeing. [Download it](#download-it-to-your-microbit).
2. Swap micro:bits. Try to open your partner's safe. **Count your tries** on paper. Take your time: it's about counting, not speed. (Be gentle with the buttons.)
3. **The maths:** each press is A or B: 2 choices. Four presses: 2 × 2 × 2 × 2 = **16** possible codes. So the most tries it can ever take is 16. How many did you need?

Trying every possible code is called **brute force**. Real crooks don't do it by hand: a computer can try **billions** of passwords a second. So how long's long enough?

| Code | How many possible | |
|---|---|---|
| 4 presses of A or B | 16 | Cracked by hand in a minute |
| 8 presses of A or B | 256 | Boring, but you'd get there |
| A 4-number phone PIN | 10,000 | Why phones lock you out |
| 8 small letters (`sunshine`) | about 200,000,000,000 | A computer could try them all |
| 3 random words (`purple tractor sandwich`), from 20,000 words | about 8,000,000,000,000 | 40 times more, and easier to remember |

**Length beats cleverness:** swapping an `o` for a `0` hardly helps, because crooks' computers try that too. Every extra random word multiplies the number by 20,000. Phones and websites also **lock you out** after a few wrong tries, so even a computer can't guess fast (Challenge 1: make your safe do it).

### Watch: how a real lock is picked
Your teacher shows you a **see-through lock**, so you can see inside.
- Inside are little **pins** in pairs, pushed down by springs. While any pin crosses the line where the middle (the part that turns) meets the outside, the lock can't turn.
- **The right key** lifts every pair to exactly the right height, so the gap between them sits on that line, all at once. Then it turns.
- **Picking:** turn the middle very gently with one tool, and push the pins up one at a time with the other. Because no lock is made perfectly, one pin catches first. Push it up to the line, and it stays there with a tiny **click**. Then the next one.
- **That's the trick:** the picker doesn't need to guess the whole key at once. The lock gives away **one pin at a time**. It's like a safe that beeps every time you get a letter right: much easier to crack than guessing all of it. (Challenge 2: build that safe!)
- Picking locks is a real hobby, called **locksport**, with its own clubs and competitions, and the same rule as at the top: only locks you own. The picks stay with your teacher.

### Then: what's my card's number?
Office doors, hotel rooms, bus passes and contactless bank cards all work the same way: a **card reader** sends out radio waves, and a tiny chip in the card wakes up and answers with its number.

1. **Build:** take last week's infrared parts out. The screen and the power lines stay, like last week (**3V** → the top **+ line**, **0V** → the top **− line**, the screen powered from the lines, pins **19** → **j26** and **20** → **j27**).
2. **The card reader:** push its eight pins into **f3** to **f10**. **Read the labels on its pins:** the order here is SDA, SCK, MOSI, MISO, IRQ, GND, RST, 3.3V. If yours is different, follow the labels.

   ![Step 1 of 2: the screen and power lines as last week, and the card reader's eight pins in f3 to f10, standing up (SDA, SCK, MOSI, MISO, IRQ, GND, RST, 3.3V).](diagrams/rfid_oled_step1.png)

3. Pin **16** → **j3** (SDA), pin **13** → **j4** (SCK), pin **15** → **j5** (MOSI), pin **14** → **j6** (MISO), **j8** (GND) → the **− line**, and the **+ line** → **j10** (3.3V). Nothing on IRQ or RST.

   ![Step 2 of 2: pin 16 to j3, pin 13 to j4, pin 15 to j5, pin 14 to j6, j8 to the minus line, and the plus line to j10. IRQ and RST aren't used. The earlier wires are faded.](diagrams/rfid_oled_step2.png)

4. **Code:** start a new project. Click **Extensions**, search **rfid**, and add **MFRC522**. Add **SSD1306_OLED** too. Then:

```python
MFRC522.init()
OLED.init(128, 64)

def on_forever():
    OLED.clear()
    OLED.write_string_new_line("Swipe a card...")
    card = MFRC522.get_id()
    OLED.clear()
    OLED.write_string_new_line("Card: " + str(card))
    music.play_tone(988, 100)
    basic.pause(2000)
basic.forever(on_forever)
```

5. [Download it](#download-it-to-your-microbit), and hold a card or key fob flat against the reader. Its number appears! **Write down the number of every card and fob in your kit,** on paper: you need them next.

`MFRC522.get_id()` **waits** until a card comes near, then hands back its number. Every card has its own number, set when it was made: no two the same.

### Then: a door with an audit trail
A real door has a list of the cards that are allowed in, and an **audit trail**: a log of every swipe, allowed or not, with the time. Change the code to this, with **your** card numbers in the list, and your names (or made-up ones). **Your box has 5 cards:** read them all, put 4 in the list with a name each, and keep 1 out as a stranger's card, to test that the door says no:

```python
MFRC522.init()
OLED.init(128, 64)
cards = [123456789, 987654321]
names = ["Ada", "Alan"]
log: List[str] = []

def time_now():
    seconds = input.running_time() // 1000
    return str(seconds // 60) + ":" + str(seconds % 60)

def add_to_log(what):
    entry = time_now() + " " + what
    log.append(entry)
    serial.write_line(entry)

def who(card):
    for i in range(len(cards)):
        if cards[i] == card:
            return names[i]
    return ""

def on_logo_pressed():
    OLED.clear()
    OLED.write_string_new_line("Last 3:")
    for entry in log[-3:]:
        OLED.write_string_new_line(entry)
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)

def on_forever():
    OLED.clear()
    OLED.write_string_new_line("Swipe your card")
    card = MFRC522.get_id()
    name = who(card)
    OLED.clear()
    if name != "":
        add_to_log("IN " + name)
        OLED.write_string_new_line("Welcome, " + name + "!")
        music.play_tone(1047, 200)
    else:
        add_to_log("DENIED " + str(card))
        OLED.write_string_new_line("ACCESS DENIED")
        music.play_tone(131, 600)
    basic.pause(2000)
basic.forever(on_forever)
```

- Two **lists** that line up: `cards[0]` belongs to `names[0]`, `cards[1]` to `names[1]`.
- `who()` looks through the list, one card at a time. Found it? It **returns** the name straight away. Got to the end without finding it? It returns `""`: nobody.
- Try a card that isn't in the list: **ACCESS DENIED**, and the log keeps its number.
- Touch the **logo** (the gold face on the front) to see the last three entries. `log[-3:]` means "the last three": negative numbers count from the end of the list.
- Click **Show data** (**Device**, with the cable in) to watch the whole log arrive as people swipe.
- The micro:bit has no real clock: `running_time()` counts from when it was switched on. Real systems use a proper clock, with the date.

### Then: add a burglar alarm
A **PIR** (passive infrared) sensor sees the warmth of a moving body: it's the thing in the corner of a room that turns the lights on, or sets off the alarm. A **reed switch** is two thin metal strips in a glass tube: bring a magnet close and they snap together, like a button pressed by a magnet. Real burglar alarms have one on every door and window, with the magnet on the door.

Now your card turns the alarm **on** as you leave, and **off** as you come in.

1. **The PIR:** its three pins in **f16** to **f18**, right next to the card reader (read the labels: VCC, OUT, GND here). The **+ line** → **j16**, pin **8** → **j17**, **j18** → the **− line**.

   ![Step 1 of 2: the card reader and the screen as before. The PIR's three pins in f16 to f18 (VCC, OUT, GND), next to the card reader: the plus line to j16, pin 8 to j17, and j18 to the minus line.](diagrams/door_alarm_step1.png)

2. **The reed switch:** its legs in **i19** and **i23**, lying along row **i** (row f has no room). **Careful: the glass is thin.** Bend the legs gently, near the ends, not at the glass. Pin **12** → **j19**, **j23** → the **− line**.

   ![Step 2 of 2: the reed switch lying along row i, its legs in i19 and i23: pin 12 to j19, and j23 to the minus line. This is the finished alarmed door.](diagrams/door_alarm_step2.png)

3. **Code:** add these near the top:

```python
pins.set_pull(DigitalPin.P12, PinPullMode.PULL_UP)
mode = "OFF"

def door_open():
    return pins.digital_read_pin(DigitalPin.P12) == 1

def someone_moving():
    return pins.digital_read_pin(DigitalPin.P8) == 1
```

4. In `on_forever`, add `global mode` as its first line, and change the `if` so a card turns the alarm on or off:

```python
    if name == "":
        add_to_log("DENIED " + str(card))
        OLED.write_string_new_line("ACCESS DENIED")
        music.play_tone(131, 600)
    elif mode == "OFF":
        mode = "ARMED"
        add_to_log("ARMED by " + name)
        OLED.write_string_new_line("Alarm on. Bye, " + name)
    else:
        mode = "OFF"
        add_to_log("OFF by " + name)
        OLED.write_string_new_line("Welcome, " + name + "!")
        music.play_tone(1047, 200)
```

5. And a **second** forever loop, at the bottom, that watches the sensors:

```python
def watch():
    global mode
    if mode == "ARMED" and (door_open() or someone_moving()):
        mode = "ALARM"
        if door_open():
            add_to_log("ALARM: door")
        else:
            add_to_log("ALARM: movement")
        OLED.clear()
        OLED.write_string_new_line("INTRUDER!")
    if mode == "ALARM":
        music.play_tone(880, 300)
        music.play_tone(587, 300)
    else:
        basic.pause(100)
basic.forever(watch)
```

- **Two forevers run side by side:** one waits for a card, the other watches the sensors. That's how the alarm can go off while the card reader's waiting.
- The alarm has **modes**: OFF, ARMED (watching) and ALARM (going off). A variable remembers which.
- `door_open()` and `someone_moving()` **return** True or False, so the `if` reads like a sentence: "if it's armed, and the door's open or someone's moving".
- **Give the PIR 30 seconds** after you plug in: it's getting used to the room. And it sees **you**: after you swipe out, keep very still, or point it away. Real alarms give you time to leave (Challenge 3).

### Test it: a test table
White-hat hackers don't hope their alarm works: they **test every way in**. Copy this onto paper, add your own rows, and tick each one:

| Do this | It should | Did it? |
|---|---|---|
| Swipe a card that's not on the list | ACCESS DENIED, in the log | |
| Swipe Ada's card | "Alarm on", and the log says "ARMED by Ada" | |
| Keep still, magnet on the door | Stay quiet | |
| Take the magnet away | Siren, INTRUDER!, and "ALARM: door" in the log | |
| Swipe Ada's card | Welcome, quiet, and "OFF by Ada" | |
| Wave while it's off | Nothing | |
| Touch the logo | The last 3 log entries | |

Then **swap with your partner**: one of you is the burglar. Can you get past the alarm without setting it off? (Try very slowly, or from the side.) Every way in that works is a **hole**: write it down, and think how you'd fix it.

### Why keep a log?
Talk about these with your partner. There's no single right answer:
- **Was it a burglar, or the cat?** The alarm went off at 2:14 in the morning. The log says it was movement, not the door. What do you think happened?
- **Fire!** The fire alarm goes off. Who's still inside? The log knows who swiped in and hasn't swiped out. (That's why schools and offices have a **fire register**.)
- **A lost card:** someone's card was used at 3 in the morning, but they say they lost it last week. What should you do? (Take it off the list, so it stops working.)
- **Delete the evidence:** a clever burglar who could wipe the log would leave no trace. That's why real systems send their logs somewhere else, far away, as it happens.
- **Who reads the logs?** Banks and big companies have whole teams whose job is reading logs, looking for anything odd: someone logging in at 3am, from another country. You've seen it already: an email saying "new sign-in to your account, was this you?" comes from a log.
- **But it's about people:** a log says where people were, and when. Who should be allowed to read it? How long should you keep it? In the UK, the law (**data protection**) says you must keep information about people safe, only use it for what you said you would, and not keep it longer than you need.
- **A real system would take a picture** of each person as they swipe, so the guard can check the face matches the card. **We don't**, on purpose: a photo of someone is information about them, and the club's rules (and good manners!) say we never take or keep photos of students. Real companies have to follow rules like this too: they must tell people about the camera, and keep the pictures safe.
- **Cards can be copied.** A crook with the right gadget can copy some cards' numbers. That's why secure doors also ask for a **PIN**: something you **have** (the card) and something you **know** (the PIN). Banks call this **two-factor**. (Challenge 4!)

### Then: fool the sensors
Every sensor only sees **one thing**, and a hacker's first question is: what exactly does it see? Fool it, and the alarm never knows. Try these on **your own** alarm:
- **The PIR sees warmth that moves.** Move very, very slowly. Or hide behind something that blocks warmth (a big sheet of cardboard, a thick coat): it can't see through it, just like it can't see through glass.
- **The door sensor only feels a magnet.** Hold a second magnet against the reed switch (borrow one), then take the "door's" magnet away. The switch still feels a magnet, so it thinks the door's shut.
- **The card reader only knows numbers.** A copied card with the same number gets straight in, and the log says it was Ada.

**Real ones get fooled too.** Many office doors have a motion sensor above them on the inside, so the door unlocks by itself when someone walks up to leave. Red teamers (white-hat hackers paid to break in) have opened doors like that from the **outside**, by pushing a helium balloon or a puff of smoke through the gap round the door, or spraying cold air from a can: the sensor sees something move, and lets them in. (Don't try those here: just know they happen.) The fix: the door also needs a button pushed, or a card swiped, to open.

**How to make it harder to fool:** use **two different senses** that watch the same thing, like your PIR and your door sensor. A trick that fools one usually doesn't fool the other. That's why real alarms have more than one sensor in each room.

### The same tricks, online
Websites get fooled the same way: they believe something they shouldn't.
- **Believing the wrong signal:** like the door that opens for a balloon, some websites have believed whatever the visitor's own computer told them, like "I'm the boss, let me in". Good websites check everything themselves.
- **Words that turn into orders (SQL injection):** imagine a robot that reads your name badge out loud and does whatever it says. Most people's badges say "Ada". A hacker's says "Ada. Now open the safe." A website that mixes what you type into its own instructions can be tricked the same way: it can't tell where your words stop and its orders start.
- **Too much for the box (a buffer overflow):** imagine a form with a box for your name, 10 letters long, and right after it a box that says "Allowed in: NO". Write a name so long that it runs over into the next box, and ends with "YES". A program that doesn't check how long something is can be overwritten like that.

The fix is the same every time, for programmers and for alarms: **never trust what comes in. Check it.** Is it a real person? Is it really a name? Does it fit in the box?

### Change it
- Change the safe's code to six presses. How many codes are there now?
- Make the siren sound different: faster, higher, or a tune.
- Add your partner's card to the door's list.
- Show the time as `2:07`, not `2:7`. (Hint: if the seconds are less than 10, add a `"0"` first.)

### Challenges: better locks, better alarms
They get harder as you go down.
1. **Lock them out:** three wrong codes on the safe, and it locks for 30 seconds. (Hint: count the wrong tries in a variable, and a `locked` variable that makes `press` do nothing.) Now try brute force again: how long could 16 tries take?
2. **A leaky safe:** make the safe beep high each time a press is right so far, and low when it's wrong. (Hint: `secret[:len(typed)]` is the start of the secret, as long as what's been typed.) Now crack your partner's: how many presses does it take? That's how picking a lock works. Then **fix it**, so it only tells you at the end.
3. **Time to leave:** after a card arms it, count down 10 seconds on the screen before the alarm starts watching, so you can get out. And when it's armed, give 15 seconds after the door opens to swipe your card, before the siren.
4. **Two-factor:** after a good card, the person must type a PIN on **A** and **B** within 10 seconds. Card and PIN both right? Welcome!
5. **A tripwire:** add Week 2's distance sensor, powered from the + and − lines now ([its wiring](diagrams/distance_oled.png): pins 1 and 2, add **sonar**). Anything closer than 20 cm while it's armed sets the alarm off. It needs holes of its own: plan where it goes first, and move it along. (It reads 0 when it hears no echo, so check `distance > 0`.)
6. **In or out?** The log says `IN` or `OUT`, and **B** shows who's inside right now: your fire register. (Hint: a list of names who are in; add or remove them.)
7. **A robot burglar:** make the micro:bit crack a safe by itself. Put the check in a function, `def opens(code):`, then try every code in a loop and count the tries. (Hint: the 16 codes are counting in binary: for each number from 0 to 15, A for every 0 and B for every 1.)

### More to try
Still going? Pick any of these: they're not in order.
- **A silent alarm:** no siren, just the log, so the burglar doesn't know they've been caught. (Banks have these.)
- **Night mode:** at night you're asleep upstairs, so the PIR would see you walking about. A mode that only watches the door.
- **Both must agree:** an alarm that's fooled by a coat moving on a hanger is annoying. Only go off if the PIR **and** the door both see something within 10 seconds. Harder to fool, or easier?
- **Hide the code:** the safe shows each letter as you type it, so anyone looking over your shoulder sees the code. Show a dot instead. (That's why cash machines tell you to cover the keypad.)
- **How far can it read?** Move a card slowly towards the reader. Does it read through a book? Your hand? A metal pencil tin? (That's why some people keep bank cards in a metal wallet.)
- **Treasure chests:** turn your card and fob into treasure chests for an adventure game: gold, a potion or a monster. Keep `hp` and `gold` as the player's **stats**, and a list of chests already `opened`. Hide the cards round your table, and play each other's games. (Or write the loot onto each card's chip: `MFRC522.write("gold")`, and `MFRC522.read()` to read it back.)
- **A remote-control safe:** type the safe's code on last week's infrared remote. (The receiver used pin 8, and so does the PIR: move one.)

### Download it to your micro:bit
1. Plug the USB cable into the micro:bit, in its slot on the breakout board.
2. Click **Download**.
   - **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps. Your browser pops up a list with your micro:bit in it: click it, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
   - **Every time after that,** it goes straight onto your micro:bit: nothing else to do.
3. Watch the light on the back flash. Now your code is running on the real micro:bit, and your circuit!
4. Changed your code? Download it again.

### Before you go
- Unplug the USB cable, then put every part back in the kit box (count the cards and fobs, and the magnet!), so it's all there next week. Keep your paper with the card numbers in the box too.
- **Show your family** at pickup: let them try to crack your safe, and tell them what a log is for.
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, or copy the **link** onto paper. It opens in MakeCode at home, no account needed. More: [Keeping your projects](../saving.md).

---

[← Week 3](week_3.md) · [All weeks](students.md) · [Week 5 →](week_5.md)
