# Week 6 · micro:bits: Python Hackers
## Fool the sensors
Try these on your own alarm. The Python editor: https://python.microbit.org/

![Every sensor sees just one thing. The PIR only sees warmth that moves: move very slowly, or hide behind card. The door sensor only feels a magnet: hold a second magnet against it. The secret code only knows the right presses: watch over someone's shoulder as they type it.](../../ideas/fool_sensors.png)

Every sensor only sees **one thing**, and a hacker's first question is: what exactly does it see? Fool it, and the alarm never knows. Try these on **your own** alarm:
- **The PIR sees warmth that moves.** Move very, very slowly. Or hide behind something that blocks warmth (a big sheet of cardboard, a thick coat): it can't see through it, just like it can't see through glass.
- **The door sensor only feels a magnet.** Hold a second magnet block against the sensor (borrow another pair's door magnet for a minute), then take the "door's" own magnet away. The sensor still feels a magnet, so it thinks the door's shut.
- **The secret code only knows the right presses,** not who's pressing them. Watch over your partner's shoulder as they type it (that's called **shoulder surfing**), and you're in. (That's why cash machines tell you to cover the keypad.)

### The door that opens itself: a REX sensor
Your PIR is an alarm: it shouts when something moves. But lots of office doors have a PIR used the other way round. It sits above the door, **on the inside**, and unlocks the door by itself when someone walks up to leave, so nobody needs a card to get **out**. It's called a **REX** sensor: **R**equest to **EX**it.

Put one in the wrong place, and it lets people **in**. Red teamers (white-hat hackers paid to break in) have opened doors like that from the **outside**:
- **It can see the gap.** Aimed at the door, not straight down, it sees the gap round the door. Push a helium balloon or a puff of smoke through the gap, or spray cold air from a can through it: the sensor sees something move, and unlocks.
- **It's too far forward.** If someone on the outside can reach over or round to where it's looking, they're "inside" as far as it knows.

(Don't try those on a real door: just know they happen.) **The fix:** point it straight down, at the floor just inside the door, away from the gaps, and make the door also need a button pushed, or a card swiped, to open. Sound the alarm if it's held open too long.

### Or just ask: social engineering
Of course, you don't need to fool the REX sensor if you can talk your way in. Hackers call it **social engineering**: hacking people instead of machines. It's often the easiest way in, because most people are kind, busy and don't want to be rude:
- **Tailgating:** walk in right behind someone who's swiped their card. Most people hold the door.
- **"I've forgotten my card":** look a bit stressed, carry a coffee and a laptop, and someone lets you in.
- **Dress the part:** a hi-vis jacket and a clipboard, a delivery parcel, or "I'm here to fix the printer".
- **Ring up:** "Hi, it's IT. We're fixing your account: what's your password?"

No alarm, no log, no sensor can stop someone who's let in. **The fix is people:** at a door that needs a pass, it's fine (and kind to everyone inside) to say "Sorry, you'll need to sign in at reception". Nobody real needs your password, ever.

**Crooks do this to everyone, online and off.** A message that says it's from your bank, a game, a friend or your mum, or someone at the school gate who says "your dad sent me", is social engineering too. Never let a stranger in, never go with one, and fetch a grown-up you trust. At the end of today you'll [spot the phish](w6_phishing.md), and set up a family password that beats it.


**How to make it harder to fool:** use **two different senses** that watch the same thing, like your PIR and your door sensor. A trick that fools one usually doesn't fool the other. That's why real alarms have more than one sensor in each room.

### The same tricks, online
Websites get fooled the same way: they believe something they shouldn't.
- **Believing the wrong signal:** like the door that opens for a balloon, some websites have believed whatever the visitor's own computer told them, like "I'm the boss, let me in". Good websites check everything themselves.
- **Words that turn into orders (SQL injection):** imagine a robot that reads your name badge out loud and does whatever it says. Most people's badges say "Ada". A hacker's says "Ada. Now open the safe." A website that mixes what you type into its own instructions can be tricked the same way: it can't tell where your words stop and its orders start.
- **Too much for the box (a buffer overflow):** imagine a form with a box for your name, 10 letters long, and right after it a box that says "Allowed in: NO". Write a name so long that it runs over into the next box, and ends with "YES". A program that doesn't check how long something is can be overwritten like that.

The fix is the same every time, for programmers and for alarms: **never trust what comes in. Check it.** Is it a real person? Is it really a name? Does it fit in the box?

---

Done? Go back to the tab with [Week 6's page](../week_6.md) for the next one: [secret messages](w6_secret_messages.md).
