# Intro Scratch Course: Teacher's Guide
For whoever is **running** a Scratch course: choosing the lessons, setting up, and leading each class. Assistants have their own [Assistant's guide](assistant_guide.md), which is worth reading too, because it's what they'll be doing in the room.

Why the course works this way: [README](README.md)

# How the course works
- **One class template, every week** (below). Only the tutorial changes.
- **One tutorial per week**, each standalone, so nobody needs a Scratch account and a missed week doesn't matter.
- **You choose the tutorials.** Use the [example course](example_course.md) as it is, swap some weeks, or pick all 6 yourself from the [lesson library](library.md).

# Choosing your 6 lessons
1. **Start from the [example course](example_course.md).** It's built so each week adds one new idea. Swapping a week or two for something your class will like is fine.
2. **Pick from the [library](library.md).** Every lesson there fits our template and has Change it, Stretch and Too easy? ready to go.
3. **Prefer instructions and Scratch on one screen.** Raspberry Pi's newer `editor-` projects show the instructions next to Scratch, so students don't have to keep switching tabs on the club laptops. Pick these when there's a choice (see [Good signs](choosing_lessons.md#good-signs)).
4. **Keep a build-up.** Something gentle in week 1 (a "First week" lesson in the library), and [Make Your Own](library.md#make-your-own) makes a good finish in week 6.
5. **Want to use a tutorial that isn't in the library?** That's fine, as long as it's a good intro lesson. Read [what makes a good intro lesson](choosing_lessons.md) first: it's why the library's lessons were picked, and has a checklist for trying a new one. If it passes, add it to the library so the next teacher can use it too.
6. **Write your course down.** Make a folder named for when it runs (like `Scratch 2027-01/`). Copy the [handout](handout.md) into it and change the 6 links and stretch goals to match your lessons, and give it its own short link in [SHORT_LINKS.md](../SHORT_LINKS.md). Each week's picture comes from its project: copy [tools/fetch_project_pictures.py](tools/fetch_project_pictures.py) into a `tools/` folder in your course folder, change its list to your projects and run it (or ask someone who codes to). It fills your folder's own `images/`, so the handout's picture links work there, and the example course's pictures stay as they are. Keep the credit line under each picture. That's your students' start page.

**Advanced class?** Use 2 or 3 bigger tutorials spread over the 6 weeks instead, with a checkpoint project saved at the end of each class so students without accounts can carry on.

**Starter projects:** you can share a Scratch project partway through a tutorial, as a starter project that skips a fiddly step, or as catch-up projects for students who missed a class or got stuck. Students open the link and click **See inside** (no account needed). Make them by hand in Scratch, or (if you use Claude Code) with the skill in this repo. See [Starter projects](starter_projects.md).

# Before the course
- **At most 12 students in a class** (safeguarding rules).
- **Ask the Club Manager to send families the handout link** for your course. Only the Club Manager contacts families (safeguarding rules), so don't email them yourself. Ask them to mention that a Scratch account isn't needed for class, but is great for carrying on with projects at home: families can help students make one at https://scratch.mit.edu/join
  - If they make one, ask families to **write the username and password on a card** that the student brings every week. Students forget them, and a whole class can go by trying to log in. Ask the Club Manager to explain that this is a deliberate exception: normally you never write a password down or show it to anyone. It's OK here because it's **a password just for Scratch**, used nowhere else, kept in the student's bag, and only shown to a club assistant to help them log in. It's a good chance to teach the real rule too (see [Passwords](assistant_guide.md#passwords) in the Assistant's guide).
- **Click through all 6 tutorials** on the club laptops and the school WiFi. The Raspberry Pi site sometimes renames or moves projects. If one has gone, pick another from the [library](library.md) with a similar idea, and update the library's **Last checked** column.
- **Have a backup internet plan** (phone hotspot / 5G box). The classroom WiFi let us down before.
- **Brief your assistants:** send them the [Assistant's guide](assistant_guide.md) and your course's handout. Ask them to try each week's tutorial themselves if they can.

# Each week
Same shape every week. Your job is **the whole room**: keep an eye on time, on who's stuck, and on who's bored. The assistants do most of the one-to-one help.

## Before students arrive
- Put the week's tutorial link up on the big screen, plus the handout's short link, [mtg101.github.io/CCC/scratch](https://mtg101.github.io/CCC/scratch) (or put its [TV version](https://mtg101.github.io/CCC/scratch/tv) on the big screen). Your own course's handout has its own short link.
- Assistants set up the laptops: charged, logged in, open on the week's tutorial link, and the club's USB-C chargers out for any that run low (see [Set up the laptops](assistant_guide.md#set-up-the-laptops)). Give them the laptop login.
- **The big TV is a touchscreen**, handy for showing things, but the touch only works when your laptop's screen is **mirrored** (duplicated) to it, not **extended** onto it (on Windows: **Windows key + P**, then **Duplicate**).
- Quick word with the assistants: what we're making, and this week's **Change it** questions (they're in the library entry).

## As each student arrives (30 seconds, not 3 minutes)
- Use the lesson's **arrival line**: "Hi, come in, grab a seat! This week we're making [the thing]. Here's the link, start from step 1, shout if you get stuck."
- **No big intro, no waiting for everyone.** Latecomers just start where everyone else started.
- In week 1, show each new student the first step or two: read the instruction, find the block, drag it in, click to test it. That's the whole loop.

## First 10 minutes: fast feedback
- Make sure everyone reaches the first "it works!" moment.
- If someone's still on setup after 10 minutes, send an assistant (or go yourself).
- **Spot the "too easy" students early**, especially in week 1, and point them at the lesson's **Too easy?** option rather than leaving them bored.

## Most of the hour: understand it, then get creative
- The assistants walk round asking the **three questions** (see their guide). Do the same whenever you're free.
- Watch for students working silently on their own. They may be fine, but make sure someone goes over and asks them about their code.
- Students who reach the goal move on to **Change it**, then **Stretch**.

## Common bugs in class
The same few things catch students out in any project. Know them, and make sure your assistants do (the full list, with fixes, is in the [Assistant's guide](assistant_guide.md#common-bugs-to-check-first)):
- **Hidden instructions** behind a **"+"** (or arrow) that students don't click open, especially in the More Scratch and Further Scratch projects. Point this out at the start of a class that uses them.
- **Script on the wrong sprite**, or **copied wrong** from the tutorial.
- **Nothing resets** when the green flag is clicked (score, position, costume).
- **"Touching color" doesn't work** unless the colour matches exactly (use the eyedropper).
- **Works only after clicking the flag twice:** several green flag scripts starting in no particular order.
- **"For all sprites" vs "For this sprite only"** variables, and **clones hearing broadcasts** too.
- **New sprite vs new costume** buttons mixed up.

## Last 5 minutes: show your family
We don't do show and tell to the class. Everyone has made the same project, so it can leave students who are behind feeling bad, and the projects all look much the same anyway. Instead:
- **Encourage students to show their family** what they made at pickup, especially anything they changed themselves.
- Remind them: no account needed, next week is a brand new project.

## Last week of the course
- Leave a few extra minutes at the end so students can show their families what they made. In Make Your Own week everyone's project is different, so it's the best one to show off.
- Tell students how to keep going at home: get a Scratch account (with their family's help), and the handout has links to more tutorials.

# After the course
- **Write down what worked and what didn't** in a `learnings.md` in your course folder, like the [2026 learnings](../Scratch%202026-11/learnings.md).
- **Update the [library](library.md):** links that moved, lessons that went really well or badly, new Change it or Stretch ideas the students came up with.

# A note on words
Two small habits that save awkward moments:
- **Say "they" when talking about a student**, or just use their name. It's easy to guess wrong from hair or clothes (styles have changed a lot since most of us were at school), and "they" is never wrong.
- **Say "your family" rather than "your mum and dad"** or "your parents". Students get picked up by grandparents, one parent, carers, older brothers and sisters, or live in two homes. "Your family" fits all of them, so nobody has to correct you or feel left out.

These are habits, not rules to get told off about. If "ask your mum" slips out, don't worry, just carry on.
