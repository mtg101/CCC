# Week 4 · micro:bits: Python Hackers
## Change it, and challenges: better locks, better alarms
Start with a quick change, then pick a challenge: they get harder as you go down. MakeCode: https://makecode.microbit.org/

![All 16 codes of the four-press safe, from AAAA to BBBB. Challenge 7's robot burglar tries every one.](../ideas/brute_force.png)

- Change the safe's code to six presses. How many codes are there now?
- Make the siren sound different: faster, higher, or a tune.
- Add your partner's card to the door's list.
- Show the time as `2:07`, not `2:7`. (Hint: if the seconds are less than 10, add a `"0"` first.)

### Challenges
They get harder as you go down.
1. **Lock them out:** three wrong codes on the safe, and it locks for 30 seconds. (Hint: count the wrong tries in a variable, and a `locked` variable that makes `press` do nothing.) Now try brute force again: how long could 16 tries take?
2. **A leaky safe:** make the safe beep high each time a press is right so far, and low when it's wrong. (Hint: `secret[:len(typed)]` is the start of the secret, as long as what's been typed.) Now crack your partner's: how many presses does it take? That's how picking a lock works. Then **fix it**, so it only tells you at the end.
3. **Time to leave:** after a card arms it, count down 10 seconds on the screen before the alarm starts watching, so you can get out. And when it's armed, give 15 seconds after the door opens to swipe your card, before the siren.
4. **Two-factor:** after a good card, the person must type a PIN on **A** and **B** within 10 seconds. Card and PIN both right? Welcome!
5. **A tripwire:** add Week 2's distance sensor, powered from the + and − lines now ([its wiring](../diagrams/distance_oled.png): pins 1 and 2, add **sonar**). Anything closer than 20 cm while it's armed sets the alarm off. It needs holes of its own: plan where it goes first, and move it along. (It reads 0 when it hears no echo, so check `distance > 0`.)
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

---

Back to [Week 4's page](../week_4.md).
