# micro:bits: Python Hackers
## Week 6: Red Team, Blue Team
Week 6 of 6. The micro:bit Python editor (where we write the code): https://python.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-hack-6](https://mtg101.github.io/CCC/mb-hack-6)** ([TV version](https://mtg101.github.io/CCC/mb-hack-6/tv))

How every class works, Python and breadboard tips, and how to ask for help: [the course page](students.md).

**Asking for help?** Say what you're trying to do and what happens instead, like "our vault's alarm works on its own, but nothing goes in the log when it goes off", not just "it's broken".

Companies pay people to break into their own buildings and computers, to find the holes before the crooks do. The defenders are the **blue team**, and the attackers are the **red team**. Today your pair builds a **vault** to guard a secret, with everything you've learned. There are no steps to follow: you plan it and build it. Then pick how you want to test it.

![Red team, blue team: the blue team builds a vault that guards a secret word, the red team tries to break in, and every hole they find goes back to the blue team as a report.](ideas/red_blue.png)

### Pick how you want to play
- **Red team, blue team:** you swap with another pair and try to break into each other's vaults. Every way in you find, you write up as a **vulnerability report**, so they can fix it.
- **Master locksmith:** design your own lock, any kind you like, even one nobody's built before. Then **you're your own red team**: you attack it yourselves, write up the holes, and fix them. Nobody else attacks it (unless you ask them to).

Both are real jobs: companies pay red teams to attack them, and locksmiths and security engineers to build things that are hard to break. Not sure? Start as a locksmith: you can always ask for a red team later.

At pickup, your families get to try.

### The rules (read these first)
Real red teams have written permission, and rules about what they're allowed to do. So do you:
- **Only the vault you've been given,** in this room, today.
- **Allowed:** pressing its buttons, swiping any card from your kit, sending radio messages in its group, moving a magnet or your hand near its sensors, watching and listening, and asking its owners questions (they don't have to answer truthfully!).
- **Not allowed:** touching its wires or breadboard, unplugging anything, looking at its laptop or its code, or breaking anything. If you think you'd need to, write it in your report instead.
- **Stop** when the owners or an assistant say stop.

In the UK, breaking into a computer without permission is against the law, even if you don't change anything (the **Computer Misuse Act**). With permission, it's a job.

### Today
Each one opens in a new tab. There's no Start here this week: plan first.
1. **[Plan your vault](tutorials/w6_plan.md)** (10 minutes): a way in, a defence, a log, and your test table. Show it to an assistant.
   - **Talk about:** what's your secret, and who are you keeping it from? How would **you** break in?
2. **[Build it one part at a time](tutorials/w6_build.md):** every part's pins, and what to do when it doesn't work.
   - **Talk about:** it worked before you added the last part? Then where's the bug?
3. **[Break in](tutorials/w6_break_in.md)** (15 minutes): think like an attacker, and write a report for every hole.
   - **Talk about:** the rules, before you start. And what makes a report useful to the owners, not just a boast?
4. **Fix it** (10 minutes): read the reports about your vault. Fix the worst hole first. Then try it again (or ask the red team to): did your fix work? (Testing the fix is part of the job.) Check your log too: does it show their attack?
   - **Talk about:** which hole was worst, and why? Would your log have caught a real burglar?

### More
- **[Finished early?](tutorials/w6_finished_early.md)** Defence in depth, a security desk, and tidying your code.

### Last few minutes: you worked like real white-hat hackers
Look at what you did today: you designed something to keep a secret safe, tested it, attacked it (or let other people attack it, and listened to what they found without getting cross), and fixed it. And as attackers, you followed the rules, wrote down exactly what you did, and helped fix it rather than showing off. That's how the people who look after banks, hospitals, phones and power stations work. The only difference is the size.

### Send it to your micro:bit
Try your code in the simulator first (on the right of the editor): it runs your program, and anything it `print`s shows under it (click **Show serial**). It can't light your LEDs or read your parts: it prints what would be on the screen instead. Then plug the USB cable into the micro:bit, in its slot on the breakout, and click **Send to micro:bit**.
- **The first time** (and whenever you swap laptop or micro:bit), follow the steps and pick your micro:bit from the list (like [connecting in MakeCode](../connecting.md)). It's slow the first time, because it puts MicroPython onto your micro:bit.
- **After that,** it goes straight on, and your circuit comes to life. Changed your code? Send it again.
- **Send to micro:bit doesn't work?** Click **Save** instead, and drag the file it downloads onto the **MICROBIT** drive.
### Before you go
- **At pickup:** leave your vault running, and challenge your family to break in. Can they get the secret? Tell them how you'd stop them. Then everything goes back in the kit box.
- **Carry on at home:** python.microbit.org has no share links. Everything on this week's pages is there to type in again at home (start from [the starter](drivers/hackers.hex)), so copy **your own changes** onto paper before you go. More: [Keeping your projects](../saving.md).

---

[← Week 5](week_5.md) · [All weeks](students.md)
