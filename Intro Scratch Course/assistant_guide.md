# Intro Scratch Course: Assistant's Guide
For everyone **helping** in a Scratch class. The teacher runs the room; you're the one walking round, getting students unstuck, and getting them thinking about their code.

You don't need to be a Scratch expert. Half the job is asking good questions.

Why the course works this way: [README](README.md). What the teacher is doing: [Teacher's guide](teacher_guide.md).

# Before each class
- **Know this week's lesson.** The teacher will tell you which one; it's on the course handout. Each lesson in the [library](library.md) has the tutorial link, **Change it** questions, **Stretch** goals and a **Too easy?** option.
- **Try the tutorial yourself** if you can, even just the first few steps. It's much easier to help when you know where students get stuck.

## Set up the laptops
Do this before students arrive, so they can start as soon as they sit down:
1. **Get the laptops out** and check each one has a good battery charge. If one is low, put it back in the rack, plug it in to charge, and take a different laptop. The rack can't come to the tables, so a laptop that runs out in class can't go back in: that's what step 6 is for.
2. **Log in.** Ask the teacher for the laptop login.
3. **Close any windows** that pop up after logging in.
4. **Open the browser** (Edge on our laptops), go to this week's tutorial link, and check it loads.
5. **Check nobody is logged in to Scratch:** open https://scratch.mit.edu/ in another tab. If someone's name is showing at the top right, sign them out. Then close that tab.
6. **Put the club's USB-C laptop chargers out** (see [CUPBOARD.md](../CUPBOARD.md#usb-c-power-supplies)), ready for any laptop that runs low during class.
7. **The big TV is a touchscreen**, handy for showing things, but the touch only works when your laptop's screen is **mirrored** (duplicated) to it, not **extended** onto it (on Windows: **Windows key + P**, then **Duplicate**). Showing a student something on it? Mirror the screen first.

# As students arrive
- Help them settle: "Hi, grab a seat, here's the link, start from step 1."
- **No waiting for everyone.** Each student starts as soon as they sit down.
- In week 1, show each new student the loop: read the instruction, find the block, drag it in, click to test it.

## Passwords
Students with a Scratch account may bring a card with their username and password on it. Families have been asked to do this, so students don't spend the class trying to remember them.
- **Let them type it themselves.** Read the card with them if they're stuck, but don't type it for them or say it out loud.
- **Use it to teach the real rule:** "Normally you never write a password down or show it to anyone. This one's OK because it's only for Scratch, you don't use it anywhere else, and the card stays in your bag. Never do this with any other password."
- **Forgotten and no card?** Don't spend the class on it. They can do the tutorial without logging in, and their family can reset the password at home.

# Helping a student who's stuck
- **Let them drive.** Try to keep your hands off their mouse and keyboard. Point at the screen and ask questions; it sticks much better when they do it themselves.
- **Ask what they're trying to do, and what isn't working.** Teach them to say it the same way when they ask for help:

  > Tell us what you're trying to do, and what isn't working. "I'm clicking the ghost but my score doesn't go up" helps us much more than "it's broken!"

  Knowing how to ask a good question is a skill in itself.
- **Look at the step before.** Most problems are a block in the wrong place, the wrong sprite selected, or a missed step.
- **Check the common bugs** below.
- **Can't fix it?** Ask the other assistants. We all know code, but not all of us are Scratch experts, and another assistant may know Scratch better or have seen this bug before. Still stuck? Get the teacher. No shame in either.

# Common bugs to check first
The things that catch students out again and again, in any project.
- **Can't see it on the small screen.** The school's touchscreen laptops have tiny screens, so Scratch doesn't fit: buttons like **Choose a Sprite** (bottom right) end up off the edge, and students have to scroll to find them. Show them where it is, or zoom the browser out (**Ctrl** and **-**; **Ctrl** and **0** puts it back), or press **F11** for full screen. (Not yet tried on the school's laptops: check it helps.)
- **Hidden instructions.** Some tutorials hide the detailed instructions, or the blocks to use, in a section you have to click open (a **"+"** or an arrow). This happens a lot in the **More Scratch** and **Further Scratch** projects. Students skip past it and get stuck. Look for anything on the step they haven't opened.
- **Script on the wrong sprite.** The code is fine, but it's on the wrong sprite (or the Stage). Check which sprite is selected.
- **Copied wrong.** A block is slightly different from the tutorial's: a different number, a different dropdown, or put in the wrong place. Compare it with the tutorial block by block.
- **Nothing resets.** The score, position or costume carries on from the last go. Add "set score to 0", "go to x: y" or "switch costume to" under "when green flag clicked".
- **"Touching color" doesn't work.** The colour has to match exactly. Use the eyedropper to pick the colour straight off the sprite or backdrop. It can also miss if another sprite is on top of the colour.
- **Works only after clicking the flag twice.** Several "when green flag clicked" scripts start in no particular order. Fix: one green flag script that broadcasts "start", and the other scripts start "when I receive start".
- **"For all sprites" vs "For this sprite only".** When making a variable, students pick the wrong one (it matters most with clones). You can't change it afterwards: delete the variable and make it again (this removes it from every block that used it, so they'll need to put those back).
- **Clones hear broadcasts too.** One message can set off every copy of a sprite, not just the original.
- **New sprite vs new costume.** The two buttons look alike, so students add a whole new sprite when they meant a costume, or the other way round.

# Questions to ask while they work
When a student is in the middle of working something out, don't jump to the three questions below. Ask about what they're doing right now:
- **What are you trying right now?**
- **What did you expect to happen? What happened instead?**
- **Which step of the tutorial are you on?**
- **Can you show me the block that should do that?**
- **What have you tried so far?**

Often just explaining it out loud is enough for them to spot the problem themselves.

# The three questions
Once something is working, walk round and ask these. This is the most important part of the job.
1. **What does this block do?** (point at one)
2. **What happens if you change the number?** (then get them to try it)
3. **What could you make it do instead?**

If the answer to 3 is "a different sound" or "a different picture", that's fine, but follow up with "and how could you change the code?". The point is they're in charge, not the instructions.

Each lesson in the [library](library.md) has some **Change it** challenges to prompt with.

# Every student, every class
- **The quiet ones.** Some students work silently on their own and never ask anything. They may be fine, but go over and ask what they're working on, then the three questions once it works.
- **Finished the tutorial?** Change it first, then the **Stretch** goals.
- **Finding it too easy?** Point them at the lesson's **Too easy?** option, and tell the teacher.

# Show your family (last 5 minutes)
We don't do show and tell to the class (everyone's made the same project, so it can leave students feeling behind). Instead:
- Encourage students to show their family what they made at pickup, especially anything they changed themselves.
- Help shy students by showing it with them.

# Tell the teacher if
- A tutorial link is broken, or the tutorial has changed.
- The WiFi or a laptop isn't working.
- A student is upset, or you're worried about anything.

# A note on words
Two small habits that save awkward moments:
- **Say "they" when talking about a student**, or just use their name. It's easy to guess wrong from hair or clothes (styles have changed a lot since most of us were at school), and "they" is never wrong.
- **Say "your family" rather than "your mum and dad"** or "your parents". Students get picked up by grandparents, one parent, carers, older brothers and sisters, or live in two homes. "Your family" fits all of them, so nobody has to correct you or feel left out.

These are habits, not rules to get told off about. If "ask your mum" slips out, don't worry, just carry on.
