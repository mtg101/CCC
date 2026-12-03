# Intro to Scratch: Assistant's Guide
For everyone **helping** in a Scratch class. The teacher runs the room; you're the one walking round, getting kids unstuck, and getting them thinking about their code.

You don't need to be a Scratch expert. Half the job is asking good questions.

Why the course works this way: [README](README.md). What the teacher is doing: [Teacher's guide](teacher_guide.md).

# Before each class
- **Know this week's lesson.** The teacher will tell you which one; it's on the course handout. Each lesson in the [library](library.md) has the tutorial link, **Change it** questions, **Stretch** goals and a **Too easy?** option.
- **Try the tutorial yourself** if you can, even just the first few steps. It's much easier to help when you know where kids get stuck.

# As kids arrive
- Help them settle: "Hi, grab a seat, here's the link, start from step 1."
- **No waiting for everyone.** Each kid starts as soon as they sit down.
- In week 1, show each new kid the loop: read the instruction, find the block, drag it in, click to test it.

## Passwords
Kids with a Scratch account may bring a card with their username and password on it. Families have been asked to do this, so kids don't spend the class trying to remember them.
- **Let them type it themselves.** Read the card with them if they're stuck, but don't type it for them or say it out loud.
- **Use it to teach the real rule:** "Normally you never write a password down or show it to anyone. This one's OK because it's only for Scratch, you don't use it anywhere else, and the card stays in your bag. Never do this with any other password."
- **Forgotten and no card?** Don't spend the class on it. They can do the tutorial without logging in, and their family can reset the password at home.

# Helping a kid who's stuck
- **Let them drive.** Try to keep your hands off their mouse and keyboard. Point at the screen and ask questions; it sticks much better when they do it themselves.
- **Ask what they're trying to do, and what isn't working.** Teach them to say it the same way when they ask for help:

> Tell us what you're trying to do, and what isn't working. "I'm clicking the ghost but my score doesn't go up" helps us much more than "it's broken!"

Knowing how to ask a good question is a skill in itself.

- **Look at the step before.** Most problems are a block in the wrong place, the wrong sprite selected, or a missed step.
- **Check the common bugs** below.
- **Can't fix it?** Get the teacher. No shame in it.

# Common bugs to check first
The things that catch kids out again and again, in any project.
- **Hidden instructions.** Some tutorials hide the detailed instructions, or the blocks to use, in a section you have to click open (a **"+"** or an arrow). This happens a lot in the **More Scratch** and **Further Scratch** projects. Kids skip past it and get stuck. Look for anything on the step they haven't opened.
- **Script on the wrong sprite.** The code is fine, but it's on the wrong sprite (or the Stage). Check which sprite is selected.
- **Copied wrong.** A block is slightly different from the tutorial's: a different number, a different dropdown, or put in the wrong place. Compare it with the tutorial block by block.
- **Nothing resets.** The score, position or costume carries on from the last go. Add "set score to 0", "go to x: y" or "switch costume to" under "when green flag clicked".
- **"Touching color" doesn't work.** The colour has to match exactly. Use the eyedropper to pick the colour straight off the sprite or backdrop. It can also miss if another sprite is on top of the colour.
- **Works only after clicking the flag twice.** Several "when green flag clicked" scripts start in no particular order. Fix: one green flag script that broadcasts "start", and the other scripts start "when I receive start".
- **"For all sprites" vs "For this sprite only".** When making a variable, kids pick the wrong one (it matters most with clones). You can't change it afterwards: delete the variable and make it again (this removes it from every block that used it, so they'll need to put those back).
- **Clones hear broadcasts too.** One message can set off every copy of a sprite, not just the original.
- **New sprite vs new costume.** The two buttons look alike, so kids add a whole new sprite when they meant a costume, or the other way round.

# The three questions
Walk round and ask these as kids get things working. This is the most important part of the job.
1. **What does this block do?** (point at one)
2. **What happens if you change the number?** (then get them to try it)
3. **What could you make it do instead?**

If the answer to 3 is "a different sound" or "a different picture", that's fine, but follow up with "and how could you change the code?". The point is they're in charge, not the instructions.

Each lesson in the [library](library.md) has some **Change it** challenges to prompt with.

# Every kid, every class
- **The quiet ones.** Some kids work silently on their own and never ask anything. They may be fine, but go over and ask them the three questions anyway.
- **Finished the tutorial?** Change it first, then the **Stretch** goals.
- **Finding it too easy?** Point them at the lesson's **Too easy?** option, and tell the teacher.

# Show your family (last 5 minutes)
We don't do show and tell to the class (everyone's made the same project, so it can leave kids feeling behind). Instead:
- Encourage kids to show their family what they made at pickup, especially anything they changed themselves.
- Help shy kids by showing it with them.

# Tell the teacher if
- A tutorial link is broken, or the tutorial has changed.
- The WiFi or a laptop isn't working.
- A kid is upset, or you're worried about anything.

# Language
- Everyone is **they**. We can't tell, and we don't need to.
- Say **"your family"**, not "your parents".
