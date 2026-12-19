# Week 4 · micro:bits: Python Hackers
## Fool the sensors
Try these on your own alarm. The Python editor: https://python.microbit.org/

![Every sensor sees just one thing. The PIR only sees warmth that moves: move very slowly, or hide behind card. The reed switch only feels a magnet: hold a second magnet against it. The card reader only reads a number: a copied card with the same number.](../ideas/fool_sensors.png)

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

---

Done? Go back to the tab with [Week 4's page](../week_4.md).
