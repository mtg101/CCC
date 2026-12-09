# Other Course Ideas
Scratch is a great start, but some kids have already outgrown it, and some will never get excited about cats and sprites. So here's a menu of other 6-week courses we could run.

Where planning has got to across all courses: [PLAN.md](../PLAN.md).

None of these are fully planned. Each one is a sketch: who it's for, what kit we need, and a rough shape for the 6 weeks. If one gets picked, it gets its own folder with a proper plan.

Courses already being planned elsewhere:
- **Intro Scratch Course** - the reusable intro course from [learnings](../Scratch%202026-11/learnings.md), see [Intro Scratch Course](../Intro%20Scratch%20Course/)
- **Microbit and MakeCode Blocks** - blocks, sensors, screen, speaker, radio, light strips on crocodile clips, see [Microbit and MakeCode Blocks](../Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/README.md)
- **Microbit Blocks to Python** - the follow-on that builds on Blocks, flipping between Blocks, Python (and JavaScript, to make the point that it's all just code), with no kit beyond micro:bits, see [Microbit Blocks to Python](../Microbit/2%20-%20Microbit%20Blocks%20to%20Python/README.md)

Concepts: bigger ideas with their own notes, not yet courses:
- **Science Ninja Team Gatchaman** - project groups, see [CONCEPT](Science%20Ninja%20Team%20Gatchaman/CONCEPT.md)
- **Butlerian Jihad** - off-grid mesh networks, see [CONCEPT](Butlerian%20Jihad/CONCEPT.md)


# Rules every course has to follow
From [learnings.md](../Scratch%202026-11/learnings.md), any course on this list needs:
- **Fast feedback** - something visibly working in the first 10 minutes of every class. No "keep following the instructions, you'll see later..."
- **A goal and stretch goals** - a simple thing everyone can do, then more for those who find it too easy. Every class is a mixed-ability class, whatever it says on the label.
- **Kids in charge of the code** - every class ends with "so what could you change?" and the answer should be about the code, not just the pictures.
- **Works with a trickle of arrivals** - 30-second intro, not a 3-minute speech. Same class template every week.
- **Doesn't need accounts or saving between weeks** - or if it does, we have checkpoints ready so nobody starts from scratch (lowercase).
- **Works when the school WiFi doesn't** - or at least has a plan B.


# At a glance

**My ideas**

| Course | Ages (rough) | Kit | Needs installs? | Good after |
|---|---|---|---|---|
| [Vibe Coding](#vibe-coding-making-things-with-ai) | 11+ | Laptops, AI tool (see age note) | No, browser | Scratch |
| [Proper Development](#proper-development-tests-source-control-and-friends) | 11+ | Laptops, source control tool | No, browser | Scratch, any text coding |
| [Vibe Coding for Proper Development](#vibe-coding-for-proper-development-one-shared-project) | 11+ | Laptops, AI tool, GitHub (see age notes) | No, browser | Vibe Coding |
| [8-Bit Retro Coding](#8-bit-retro-coding-zx-spectrum--c64) | 11+ | Laptops, browser emulators | No (optional) | Scratch, any text coding |
| [micro:bit Inventors](#microbit-inventors-a-whole-course-on-the-breadboard) | 9+ | micro:bits, breadboard kit (mostly already bought) | No, browser | Microbit and MakeCode Blocks |
| [Python Inventors](#python-inventors-python-on-the-breadboard) | 10+ | micro:bits, the Inventors breadboard kit | No, browser | micro:bit Inventors and Blocks to Python (either) |
| [micro:bit Robotics](#microbit-robotics-robots-that-see-and-move) | 10+ | micro:bit robot buggies, floor mats (pricey per student) | No, browser | Any micro:bit course |

**Other suggestions**

| Course | Ages (rough) | Kit | Needs installs? | Good after |
|---|---|---|---|---|
| [Make Music with Code](#make-music-with-code) | 9+ | Laptops, headphones | No, browser | Nothing needed |
| [Make Your Own Website](#make-your-own-website) | 10+ | Laptops | No, browser | Scratch |
| [Python Games](#python-games-with-pygame-zero) | 10+ | Laptops | Yes | Scratch or Microbit Blocks to Python |
| [How Does AI Learn?](#how-does-ai-learn) | 8+ | Laptops with webcams | No, browser | Nothing needed |
| [Codebreakers](#codebreakers-secret-messages) | 9+ | Paper, laptops | No | Scratch |
| [Pico Electronics](#raspberry-pi-pico-electronics) | 11+ | Picos, breadboards, sensors (in the cupboard) | Yes | micro:bit courses |
| [Make a Real Game in Godot](#make-a-real-game-in-godot) | 12+ | Decent laptops | Yes | Python Games |

Ages are a guess. As we learned: kids (and families) don't really know their level, so treat these as "who it's aimed at" rather than a door policy.


# My ideas
The ones I actually want to run.


## Vibe Coding: making things with AI
Everyone's talking about AI writing code. Let's show kids how to use it well, and more importantly, how to stay in charge of it.

The point isn't "type a wish, get a game". It's the same lesson as Scratch: **you are in control, the code is how you make the computer do what you want**. AI just means the code shows up faster, so the skill becomes knowing what to ask for, reading what comes back, and spotting when it's wrong.

Each kid (or pair) makes **their own game**. For a version where the whole class builds one game together and practises pull requests, see [Vibe Coding for Proper Development](#vibe-coding-for-proper-development-one-shared-project).

**Ages:** 11+

**Kit:** Laptops with a browser. An AI coding tool that makes single-page web apps.

**Big caveat - age limits:** most AI chat tools have minimum ages (often 13+, some 18+) and need accounts. Options:
- a helper drives the AI on the big screen and the kids tell them what to ask for (works at any age, and is honestly a good format)
- kids work in pairs with a helper's laptop
- check if there's a kids/education tool that's appropriate at the time we run it

Safeguarding sign-off needed before running this one.

**Shape:**
1. **Wish it into existence** - describe a simple game (click the thing, get a point), get it working in 10 minutes. Fast feedback!
2. **Read the code** - find the number that controls speed, change it by hand, see what happens. Then the colours. Then the score.
3. **The AI is wrong sometimes** - ask for something tricky, find the bug together. How do you describe a bug well? (Same as asking us for help: "it's broken!" vs "the score goes up twice when I click".)
4. **Say exactly what you mean** - writing a clear spec. Pair up: one writes the instructions, the other builds exactly what's written. Hilarity.
5. **Own project** - plan it, build it, test it.
6. **Show and tell** - demo to the class (and families at pick-up).

**Stretch goals:** ask the AI to explain a line you don't understand; rebuild a small bit in Scratch to prove you get it; make it work on a phone.

**Why it fits us:** fast feedback is built in, and it hits the "following instructions vs understanding" problem head on. Also it's what the Gatchaman project groups will be using anyway.

**Show them what one person can do.** Start the course with real examples made by an ordinary person (me!) vibe coding in my spare time, not a tech company. Show them as **short videos**: both run their AIs on a gaming PC's graphics card, so they won't run on the club laptops.
- **[KTBT: Korean Tent Bar Tropes](https://github.com/mtg101/KTBT)**: a game made in a week off work, vibe coding with Claude, with AIs running on my own PC. You play the TV producer filming a night in a Korean street bar.
  - **Be open about how it's made.** Almost all of it is AI: Claude wrote the code, a local AI invents and voices every character and writes what they say, and a local image AI draws their faces. Say so up front, and talk about it: what did the person do, and what did the AIs do? (Deciding what the game is, what makes it fun, and checking every change: the three amigos below.)
  - **Content warning: it's set in a bar.** Characters drink soju, get tipsy (their voices wobble), and talk about grown-up things like break-ups and quitting jobs. And because an AI writes the conversations live, nobody knows exactly what it'll say. So pick the video clips carefully, watch them all the way through first, and say up front that it's a bar, it's for grown-ups, and the AI wrote the words.
- **[WAISAD: When All Is Said and Done](https://github.com/mtg101/WAISAD)**: you describe a journey ("the road winds down to a river") and a 3D world builds itself round the next corner.

The point isn't "look how clever"; it's "one person, no team, no budget: you could do this too".

**It's not just games: get it to build you tools.** Some of the most useful things you can vibe code are little helpers for your own projects, made in a minute and thrown away after:
- *"Make me a webpage with the different versions of the sounds on it, so I can compare them."*
- *"Show me graphs comparing how gravity works on different planets."* Then use them to make your game's jump feel right on the Moon or on Jupiter.
- *"Make me a page with sliders for jump height and speed, so I can try them out before I change my game."*

Good in any week: when a kid is stuck choosing between two things, the answer is often "get the AI to build you something to compare them".

**The art of asking what to ask.** When you're stuck on how to ask the AI for something complicated, ask the AI. If you're happy to trust it on Python, or on Raspberry Pi Picos, remember it's also an expert on something else: using AIs. It knows what a good request looks like, what it needs to be told, and how to break a big job into steps. So you don't need the perfect request; you need to say what you want and what you don't know:
- *"I want to make this OLED screen on my Pico go as fast as possible for animations, but I don't know how to check how fast it's going. How should I ask you to write me some Python that tries different ways of drawing, times each one, and gives me a slideshow of what you found?"*
- Simpler, for class: *"I want my game to feel more fun, but I don't know what to change. What should I ask you?"*

**"Make it more fun" doesn't work.** Nor does "make it look nicer". Say that to an AI, or to a team of game designers, and you get a guess: nobody knows what *you* mean by fun or nice until you say. So either say exactly what you mean (*"make the enemies a bit faster each level"*), or, if you don't know yet, step back and ask for help working it out: *"This game works, but it's missing a fun factor. Help me think of ways we could make it more fun, and how we could try each one."* Then pick the ideas you like and try them one at a time. Same for "nicer": *"Give me three different looks for this game, so I can pick one."*

**Using the AI well: tips to teach.** Most people have typed a question into a chat AI, but never thought about how to get the best out of it. Teach these as the course goes, mostly in weeks 3 and 4 (see the end).

*Give it what it can't see*
- **Context first.** Say who you are and what you've got: *"I'm 12, new to Python, using a Pico with a 128x64 OLED screen."* You get a different, better answer than from the bare question.
- **Paste, don't describe.** Give it the exact error message, the code, or a screenshot. "It says something about a bracket" wastes a go.
- **It can't see your screen.** It doesn't know if the code ran, what the game looks like, or what you changed by hand. When it says "that should work", it hasn't tried it. You're its eyes.

*Stay in charge of the change*
- **One thing at a time.** Small requests, check each one. "Add levels, sound, a shop and a boss" comes back as a big mess you can't check.
- **Say what not to touch.** *"Only change the jump. Leave everything else as it is."* AIs love tidying things you didn't ask about.
- **Ask for options, not an answer.** *"Give me three ways to do this, and what's good and bad about each."* Then you're the one deciding.

*Don't trust it too easily*
- **It wants to agree with you.** *"Is this a bug?"* gets a yes. *"What's wrong with my idea?"* gets something useful. Ask it to argue against you.
- **It's confidently wrong sometimes,** and can make up commands that don't exist. Ask *"How sure are you? How could we check?"*, then check.

*When it's going round in circles*
- **Work out the cause before fixing.** *"Don't change any code yet. Tell me what you think is causing this."* That breaks the fix, break, fix loop.
- **Go back and start again.** Go back to the last copy that worked and describe the problem a different way. Fifteen failed fixes on top of each other only make it worse.
- **Fresh chat.** Long chats get muddled. *"Write a summary of what we've built and decided, so I can start a new chat."* Then paste that into a new one.

*Make it teach you*
- **Hints, not answers.** *"Give me a hint, not the code."* Or *"Explain it like I'm 11."* The best way to actually learn, and it keeps the student in charge.
- **Keep a prompt notebook.** When a request works really well, write it down and use it again: your own book of spells.

*Stay safe*
- **Never paste** passwords, your address, or anyone's personal details into an AI. Cover this in week 1, and include it in the safeguarding sign-off.

Where they fit: week 3 (the AI is wrong sometimes) gets "it wants to agree with you", "how sure are you?", "work out the cause before fixing" and "go back and start again". Week 4 (say what you mean) gets context, paste don't describe, one thing at a time, and what not to touch. The prompt notebook runs all course: students leave with their own, as well as their game.

The AI answers with a better request (or a few questions back), and you check it says what you meant before you send it. You're still in charge: you decide what you want and whether the answer makes sense. The AI just helps you put it into words. Good for week 4 (saying exactly what you mean), and any time a student says "I don't know what to ask".

**This club's courses were vibe coded too, but not with "make me a coding club, no mistakes".** The courses on this site (the [Intro Scratch Course](../Intro%20Scratch%20Course/README.md) and the [micro:bit courses](../Microbit/README.md)) were planned with Claude. How they were made is a good example of a person staying in charge, and it's not a game, so it shows students that vibe coding is for more than games:
1. **Do it for real first.** I ran the first Scratch course myself, with no AI planning, and wrote notes after every class. Those became the [learnings](../Scratch%202026-11/learnings.md): every class is a mix of levels, students need to see something working fast, and there needs to be more for those who find it too easy. That's experience the AI can't have: it wasn't in the room.
2. **Then plan with the AI.** I gave Claude the learnings and asked it to help plan new courses. Once I'd worked out what makes a good tutorial (see [choosing lessons](../Intro%20Scratch%20Course/choosing_lessons.md)), Claude did the busy work: going through lots of tutorials, checking each one against those rules, and writing up the guides.
3. **Use what other people made.** The Claude skill that builds Scratch starter and catch-up projects was first made by Tom (another vibe coder) and his Claude. I took it and used it for our courses, and got Claude to test it: it builds the projects and plays them in a real Scratch, and GitHub now re-checks it every week (see [TESTS.md](../TESTS.md)).
4. **Check everything, then make it better.** I read through every course, spotted what was wrong or wouldn't work in our club, and refined it with Claude, over and over. You can see it in [the history](https://github.com/mtg101/CCC/commits/main/): over 130 changes so far.

Using the AI saved me a lot of time, and let me spend my time where my experience counts (what actually happens in a classroom, and what our students need) while Claude did the busy work. It's the three amigos (below) again: I was product and tester, and checked the developer's work; Claude did most of the typing.

In class: open the [learnings](../Scratch%202026-11/learnings.md) next to the [lesson library](../Intro%20Scratch%20Course/library.md) and ask the same question as for KTBT: *what did the person do, and what did the AI do?*

**The three amigos: when you vibe code, you're the whole team.** In real development teams, before anyone builds a new feature, three people talk it through. They're known as the "three amigos", and each one asks a different question:
- **Product** (the business person, or the customer): *what* should it do, and why? What problem does it solve?
- **Developer:** *how* will we build it? And the things nobody else thinks to ask: what if lots of people use it at once? Is it safe from people trying to break in or cheat? When it crashes, how will we find out why? Can we go back if a change breaks it?
- **Tester:** what could go wrong, and *how will we know it works*?

Each one spots things the other two miss. When you vibe code there's no one else in the room. The AI can write the code, but writing code is only a small part of any of the three jobs: deciding what to build, working out how it should be built, and checking it really works are still yours. So you have to be all three, or at least know what each one does, so you can ask the AI to play that role:
- **Product:** say clearly what you want (week 4 is all about this). Or get the AI to help: *"Before you write any code, ask me questions about what I want this game to do."*
- **Developer:** the AI types the code, but the developer's thinking is yours. Decide how it should be built, and make sure you understand what you get: *"How does this work? Explain the bit that moves the ball."* If you can't follow the answer, the next bug will be hard to fix. And ask the developer's questions, because the AI won't raise them unless asked:
  - **Scale:** *"What happens if 1,000 people play this at once?"*
  - **Security:** *"How could someone cheat at this, or break it on purpose?"*
  - **Logs:** *"When it crashes, how will I know what went wrong? Add some logging."*
  - **Version control:** save a copy that works before every change, so you can go back. (The [Proper Development](#proper-development-tests-source-control-and-friends) course does this properly.)
- **Tester:** ask *"What could go wrong with this? Give me a checklist to test it."* Then **try it yourself**: an AI checking its own work tends to say it's fine.

In class this can be a game: in threes, each kid wears one hat for a change (asks the product, developer or tester questions), then the hats move round. Week 3 is the tester's week, week 4 the product's.

**Will it fit in an hour? Waiting for the AI.** On a big project, one AI fix can take 15-20 minutes. That kills a 1-hour class: after late arrivals (~10 min) and show and tell (~10 min) there are about 40 minutes of making. At ~1 minute per change that's 15-20 goes at ask, check, ask again. At 15 minutes it's 2 goes, which is the "keep going, you'll see it later" problem from the [2026 learnings](../Scratch%202026-11/learnings.md), only worse.

How long the AI takes depends on how big the project is and how much the AI does each time. So:
- **Rule of thumb: if one change takes more than ~2 minutes, the project or the tool is wrong for class.**
- **Keep each week's project tiny.** One HTML page, a few hundred lines.
- **A ready-made starter for each week**, prepared by helpers. Week 3 doesn't depend on week 2 having worked, and latecomers and kids who missed a week can still join in.
- **Testing means a checklist the kids write**, not an automated test suite the AI runs every time. Before asking for a change, kids write what they'll check ("click the target, score goes up by exactly 1"), then work through it when the change comes back.
- **Give kids something to do while the AI works.** Before pressing go, write down what you expect to change. While it runs, write the next request, or your partner reads the code that came back last time. Pairs swap roles: one types the request, the other checks the result.
- **Pick fast over clever.** A chat tool that makes single-page apps, a fast model, short requests. Not agent tools that run whole test suites.
- **Watch out for a queue.** If one helper drives the AI for the whole class, kids wait for each other's changes as well as for the AI. Aim for one helper per table (or per 2-3 pairs).

**Before committing:** do a timed dry run at home. Build the six weeks' games with the actual tool and model we'd use in class, and time each change. If most come back in under 2 minutes, it works in an hour. If not, the fix is smaller projects or a faster tool, not longer classes.


## Proper Development: tests, source control and friends
The stuff real developers do that isn't writing code: tests, source control, undoing mistakes, working on the same project as someone else without wrecking it.

Scratch and MakeCode aren't good for this (you can copy and paste bits around, but that's not really version control or testing), and even Python on its own doesn't make it feel necessary. It needs projects big enough, and changing fast enough, that things break. So we start from a **ready-made game** (written by us) that's big enough to break, and the kids change it by hand.

No AI in this one. For the version where AI writes the changes, see [Vibe Coding for Proper Development](#vibe-coding-for-proper-development-one-shared-project).

**Ages:** 11+

**Kit:** Laptops with a browser. Some kind of source control kids can use without a command line (e.g. a web-based Git tool, or VS Code's built-in Git buttons). GitHub accounts are 13+, so the same kind of age caveats as Vibe Coding: helpers' accounts, or a shared class account.

**Shape:**
1. **It worked yesterday!** - make a change to the game that breaks it. How do you get back? Save points / commits as "game save before the boss fight".
2. **What changed?** - look at a diff. Spot the one line that broke it.
3. **Prove it works** - write a test ("when I click, the score goes up by exactly 1"). Watch it fail, fix it, watch it pass.
4. **Tests catch mistakes** - your partner adds a feature, run the tests, see what it broke without anyone noticing.
5. **Working together** - two people changing the same project. Branches, merging, and what happens when you both change the same line.
6. **Show and tell** - show your project and its history: "here's where it broke, here's how we found it".

**Stretch goals:** write the test first, then write the code to make it pass; read someone else's history and explain what they did; make a bug on purpose and see if your partner can find it from the history.

**Why it fits us:** it's the "you are in control" message again, at a bigger scale. Not very fast feedback on its own, which is why the [combined course](#vibe-coding-for-proper-development-one-shared-project) might be the better way to run it.

**Tools and tech stack:** the tools real developers use every day. Pick a few rather than all of them; each one should solve a problem the kids have just hit.
- **An IDE (e.g. VS Code):** a proper editor instead of a text box. Colours that show what's code and what's text, red squiggles that spot mistakes before you run anything, find-and-replace across the project.
- **Version control with Git and GitHub:** the big one, and what most of the Shape above is really about.
  - **The basics:** commits as save points with a message saying what changed and why; the history as a list of every save; going back to one that worked.
  - **Diffs:** what exactly changed between two saves, line by line. The fastest way to check what someone (or something) changed.
  - **GitHub:** a copy of the project online, so it's backed up and you can work on it from home. Push to send your saves up, pull to get everyone else's.
  - **Working together:** branches so two people can work at once without treading on each other, then merging them back. Two ways teams do it: **trunk-based** (everyone makes small changes straight onto the main version, often) and **Gitflow-style** (bigger features built on their own branches, merged when finished). Try both in pairs and see which causes fewer clashes.
  - **Clashes (merge conflicts):** what happens when you both change the same line, and how to sort it out. Do one on purpose so it isn't scary when it happens for real.
- **Docker containers to run websites locally:** "it works on my machine" and how to stop saying it. The whole website (server, database, the lot) runs the same on every laptop.
- **Browser developer tools (F12):** probably the best one to start with. No install needed, and instant feedback: inspect any page (even a real website), change the colours and text live, see errors in the console. Great for "why doesn't my game work?"
- **A debugger:** pause the game mid-run, look at what the score actually is, step through one line at a time.
- **Live reload:** save the file and the page updates by itself. Small thing, big boost to fast feedback.
- **Publishing it (e.g. GitHub Pages):** put the game on the real internet so families can play it on their phones at pick-up. Turns show and tell into "here's my link".
- **Code review / pull requests:** your partner checks your change before it goes in. The same as reading a diff, but with a person saying "are you sure?"
- **Tests that run by themselves (CI):** every time you save to GitHub, the tests run and you get a green tick or a red cross. Stretch goal, and probably a helper demo.
- **Issue tracker or to-do board:** write down bugs and ideas as tickets, then tick them off. Good for planning the own-project week.
- **Linting and formatting:** tools that tidy up the code and nag about likely mistakes. Handy for reading code someone else wrote.

**Kit catch:** VS Code and Docker need installing, but this course is meant to need only a browser. Options: helpers set the laptops up before the course; use browser versions instead (vscode.dev, or GitHub Codespaces, which gives VS Code and a container in the browser with nothing to install, but needs a GitHub account, so 13+); or show Docker as a helper demo on the big screen rather than having every kid run it.


## Vibe Coding for Proper Development: one shared project
The two ideas above, together. When AI writes code fast, tests and source control are what stop it breaking the thing that worked yesterday, so the AI gives Proper Development the fast-changing, easy-to-break project it needs.

The difference from Vibe Coding: there's **one shared project** for the whole class, not a game each. That's what makes pull requests, review and merge conflicts real rather than made-up exercises. It's how real open-source projects work.

**Ages:** 11+

**Kit:** Laptops with a browser, an AI coding tool, and a GitHub repo for the class game. Same age limit and safeguarding caveats as [Vibe Coding](#vibe-coding-making-things-with-ai), plus GitHub accounts (13+).

**How it works:**
- **In class:** we vibe code the shared game together for the hour. Pairs each take one small change, made on their own branch.
- **Between classes:** students vibe code (or write by hand) their own additions, each on their **own branch**.
- **Next class:** we review the changes together as pull requests, and **only the teacher can merge**. GitHub can enforce that: protect the main branch so changes need the teacher's approval, and nobody can break the class game by accident.

**Shape (rough):**
1. **Start the game** - the class decides what to build and the teacher drives the AI on the big screen. Commit it. Look at the history: there's our first save.
2. **First pull requests** - each pair asks the AI for one small feature on its own branch. Review a few on the big screen: read the diff, try it, merge it.
3. **Prove it works** - write a test checklist for the game (or one real automated test, set up by helpers). A pull request that breaks a test gets "not yet, because...".
4. **Clashes** - two pull requests change the same thing. Sort the merge conflict out together.
5. **Tickets** - put the ideas and bugs on a to-do board, and each pair picks one.
6. **Show and tell** - publish the game (e.g. GitHub Pages) and show the history: who added what, what broke, how we fixed it.

**Why it's good:**
- **Fixes the waiting problem:** the long AI runs happen at home, where 20 minutes doesn't matter. Class time goes on reviewing, deciding and merging, which is the "you are in control" part anyway. In-class changes still need to be small and quick (see "Will it fit in an hour?" under Vibe Coding).
- **Covers Proper Development properly:** branches, diffs, pull requests, code review and merge conflicts all come up because they're needed.
- **Review is the lesson:** on the big screen, look at the diff, try the change, ask "does it do what it says? did it break anything?" Kids explain their own change, and saying "not yet, because..." is fine.

**Things to watch:**
- **Not everyone will do homework,** or has a laptop at home (see the family-laptop hogging in the learnings). The class session has to work for kids who did nothing between weeks. Homework branches are the extra for those who want more, which fits "more for those who find it too easy".
- **Review takes time.** Ten pull requests is too many for one hour. Keep them small (one feature each), and maybe review a few on the big screen, with helpers reviewing the rest at tables.
- **Clashes:** several branches changing the same code will conflict. That's a good lesson, but the teacher needs time to sort them out, or should ask the kid to update their branch.
- **Accounts and safeguarding:** GitHub and most AI tools are 13+, and home use means parents have to be on board. Use a private repo (or GitHub Classroom), and don't put kids' real names in public.


## 8-Bit Retro Coding: ZX Spectrum & C64
The computers I learned on. 48K of memory, and you could make them do anything if you knew where to `POKE`.

Old machines are actually great for learning how computers really work: there's no operating system in the way, the screen is just memory, and you can change the border colour with one instruction. Instant feedback, 1982 style.

**Ages:** 11+ (the assembler part is properly hard, but it's tiny steps, and the BASIC part works for younger)

**Kit:** Laptops with a browser-based emulator (e.g. [8bitworkshop](https://8bitworkshop.com/) has C64 and assembler support built in, check current platform list). Optional: Fuse (Spectrum) and VICE (C64) desktop emulators. Bonus: if anyone has a real Spectrum or C64 in their loft, bring it in for show and tell!

**Recommendation:** pick **one** machine per course. Two different CPUs (Z80 vs 6502) in 6 weeks is too much. C64 probably has the better tooling and sprites; the Spectrum has the better nostalgia for UK families. Maybe run one, then the other next term.

**Shape:**
1. **BASIC** - `10 PRINT "HELLO"` / `20 GOTO 10`. Fill the screen in 30 seconds. Then make it ask your name. Fast feedback.
2. **POKE and PEEK** - the screen and border are just memory. `POKE 53280,2` (C64) / `BORDER 2` and `OUT 254,2` (Spectrum) - change the colour by writing a number to the right place.
3. **First assembler** - the same border change, but in machine code. Three instructions. Then make it flash. Notice how *fast* it is compared to BASIC.
4. **Loops and keys** - a loop in assembler, read the keyboard, move a character around the screen.
5. **Sprites / graphics** - C64 hardware sprites, or Spectrum user-defined graphics. Draw your own 8x8 character on graph paper first.
6. **Make a tiny demo** - border stripes, a scrolling message, some beeps. Demoscene style. Show and tell.

**Stretch goals:** make a sound effect; count how many bytes your program is; find out how much memory a phone has compared to a Spectrum (and how much a Scratch project uses).

**Why it fits us:** surprisingly fast feedback, and it really shows kids there's no magic, just numbers in memory. Good for the "already did the Scratch in 5 minutes" kids.


## micro:bit Inventors: a whole course on the breadboard
Breadboards, LEDs, resistors, buttons and OLED screens cost hundreds of pounds, too much for one week of one course. So the Blocks course's Week 6 previews real electronics cheaply (a light strip on crocodile clips, about £40 for the class), and the breadboard kit is **only bought if we run this course**, which uses it for all six weeks.

Students stay in MakeCode **Blocks**, which they already know from [Microbit and MakeCode Blocks](../Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/README.md). The new thing each week is the electronics, not the code. It builds on that course's Week 6, where they first [wire up real lights](../Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/week_6_kit.md) with crocodile clips. Week 1 here brings in the breadboard, and that a breadboard is for **prototyping**: trying an idea out before building it for real.

**Ages:** 9+ (whoever's done the Blocks course)

**Kit:** costed in the Blocks course's [shopping list](../Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/BOM.md#for-microbit-inventors-only-if-we-run-it-the-breadboard-kit), about £205 for a class in pairs: the Kitronik prototyping boards (breakout and breadboard), LEDs, resistors, the tall buttons (tactile switches), OLED screens, potentiometers (turning knobs), light sensors (LDRs) and a few servos. It reuses the Blocks course's light strips and crocodile clips. **No soldering**: pins 19 and 20 for the screens get hammer headers (tapped in, no solder).

**Where it fits:** after the Blocks course, before or after [Microbit Blocks to Python](../Microbit/2%20-%20Microbit%20Blocks%20to%20Python/README.md): a choice for students who'd rather build things than type Python. After it: [Python Inventors](#python-inventors-python-on-the-breadboard) (the same breadboard, in Python) or [Pico Electronics](#raspberry-pi-pico-electronics).

**Shape:**
1. **Your own buttons** - what a breadboard is and why we prototype on one, then an LED and a button on it. Press your button, not the micro:bit's. ([traffic_lights.md](../Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/traffic_lights.md)'s "Getting started" and Step 1 are already written, from when this was in the Blocks course.)
2. **Pedestrian crossing** - [traffic lights](../Microbit/1%20-%20Microbit%20and%20Makecode%20Blocks/traffic_lights.md) plus a button, and a beeping "green man" from the micro:bit's speaker.
3. **Dimmers and knobs** - fade an LED smoothly, then turn a potentiometer to set the brightness.
4. **Sensing the room** - a light sensor on the breadboard: a night light, then a "someone opened the box" alarm.
5. **Words on a screen** - wire up the OLED screen and show a score, a message or a sensor reading.
6. **Invent a gadget** - put the parts together: a reaction game with LEDs, buttons and the screen, a light-strip scoreboard, an alarm. Show your family at pickup.

**Stretch goals:** a servo that waves when you press a button; radio between two breadboards (a doorbell for the next table); flip a working gadget to Python and see what it looks like.

**Following our rules:** every circuit gets a wiring diagram from `tools/draw_wiring.py`, and every week has a no-kit version, with a general handout pointing to separate kit and no-kit handouts, each with its own short link.

**Why it fits us:** fast, very visible feedback (a real light comes on), gets proper use out of kit we're paying for, and suits the students who'd rather make a thing than a game.


## Python Inventors: Python on the breadboard
Where the two follow-on courses meet. After the Blocks course, students go one of two ways: [Microbit Blocks to Python](../Microbit/2%20-%20Microbit%20Blocks%20to%20Python/README.md) (Python, no kit) or [micro:bit Inventors](#microbit-inventors-a-whole-course-on-the-breadboard) (the breadboard, in Blocks). This course is for students who've done either one: Python **and** the breadboard. One language in the class (Python), so students can help each other and helpers aren't switching between Blocks and Python.

**Ages:** 10+

**Kit:** the Inventors breadboard kit, if we've bought it: nothing new. The OLED screens get proper use here, since whole words and numbers on a screen make programs look like "real" programs.

**A head start:** Blocks to Python first had a "kit track" with an OLED screen every week. We dropped it (that course is now micro:bit only), but its session plans are kept as [notes](Python%20Inventors/oled_sessions_notes.md): untested, with the questions to answer on a real screen first.

**Rough shape:** each week, one circuit from Inventors (screen, buttons, knob, light sensor, LEDs), coded in Python. Students who did Inventors know the wiring and learn the code; students who did Blocks to Python know the code and learn the wiring. Ends in MicroPython on python.microbit.org, which is where text code and electronics really meet.

**Following our rules:** wiring diagrams from `tools/draw_wiring.py`, and every week has a no-kit version with its own handout and short link.

**To decide:** whether it's MakeCode Python (the simulator still helps) or straight to MicroPython; and how to start a class where half know the wiring and half know the Python (pairs, one of each?).


## micro:bit Robotics: robots that see and move
Robots that drive around a floor mat, follow lines, see obstacles and do what you've coded. Very cool, and the most "wow" of any micro:bit course. The catch is the kit.

**Ages:** 10+

**Kit:** a robot buggy that the micro:bit plugs into (several makers do one: Kitronik, DFRobot and others), with line-following and distance sensors, plus printed floor mats (tracks, mazes, a city). Fancier ones add a small camera that recognises colours, faces or tags. **The cost is the problem:** a buggy is tens of pounds each (to check), a camera more, and a class needs a fair few even in pairs or threes. Not one per student. Spare batteries matter too: flat buggies end a class.

**Rough shape:** drive in a square, follow a line, stop before the wall, find your way round a maze, race or play robot football, then a final challenge on the big mat. Everything in Blocks first, with a Python option for students who've done Blocks to Python.

**Before planning:** price a class set properly (per robot, per pair, and the mats), see if the club, the school or a sponsor might fund it, or if anyone lends robots to clubs. And test one buggy: how robust is it, and how long do the batteries last?

**Why it fits us:** very visible, physical feedback, and group work for free (one robot per small team). It suits the [Science Ninja Team Gatchaman](Science%20Ninja%20Team%20Gatchaman/CONCEPT.md) idea of project groups.


# Other suggestions
Other ideas that came up while brainstorming. Good options, but not ones I've picked myself yet.


## Make Music with Code
Code that makes music, live, while you change it. No sprites, no setup, just sound.

**Ages:** 9+

**Kit:** Laptops and headphones (lots of headphones, or this will be the loudest class ever). Browser-based: [Strudel](https://strudel.cc/) runs in a browser with nothing to install. [Sonic Pi](https://sonic-pi.net/) is the classic (needs installing, has a great built-in tutorial, and Raspberry Pi has [projects for it](https://projects.raspberrypi.org/en/projects?software%5B%5D=sonic-pi)).

**Shape:**
1. **Make a beep** - one line plays a note. Change the number, change the note. Then a drum loop.
2. **Loops and patterns** - repeat a beat, layer a bass line on top.
3. **Melody** - play a tune you know (start with something simple everyone knows).
4. **Randomness** - let the computer improvise. Random notes from a scale.
5. **Build a track** - intro, verse, drop. Work in pairs or small groups.
6. **Live gig** - perform your track live to the class, changing the code as it plays.

**Stretch goals:** make the music for a Scratch game; sample your own voice; work out what makes something sound "happy" vs "spooky".

**Why it fits us:** the fastest feedback of anything on this list, and it grabs the kids who don't care about games. Ties in nicely with the micro:bit Techno:bit stuff.


## Make Your Own Website
HTML, CSS and a bit of JavaScript. Every kid uses websites, few know they can just... make one.

**Ages:** 10+

**Kit:** Laptops with a browser. An online editor like [CodePen](https://codepen.io/) (live preview as you type, no install), or just a text editor and a browser. Free hosting at the end via something like GitHub Pages if families want it online.

**Shape:**
1. **Hello web** - a page about you. Heading, paragraph, picture. Save, refresh, see it.
2. **Make it pretty** - CSS colours, fonts, borders. Change one line, the whole page changes.
3. **Links and pages** - a mini site about something you're into (a game, a band, a football team, a pet).
4. **Make it do things** - a button that changes something. First JavaScript.
5. **A tiny game or quiz** - click counter, quiz, or "choose your own adventure" (like Class 3's book, but on the web).
6. **Publish and show** - get it online (with family permission) and show the class.

**Stretch goals:** make it look good on a phone; animate something with CSS; view source on a real website and find something you recognise.

**Why it fits us:** fast feedback (edit, refresh), real-world skill, and the "choose your own adventure" from the Scratch course carries straight over.


## Python Games with Pygame Zero
The step from blocks to text, aimed at kids who've done Scratch. [Pygame Zero](https://pygame-zero.readthedocs.io/) is designed for exactly this: a game in a handful of lines, no boilerplate.

**Ages:** 10+

**Kit:** Laptops with Python and Pygame Zero installed (e.g. via [Thonny](https://thonny.org/), which is beginner friendly and also works with the Pico). Needs a setup session on the laptops before the course starts.

**Shape:**
1. **A character on the screen** - draw an actor, move it with the arrow keys. Same idea as Scratch, now in text.
2. **Collect things** - collisions and a score. (Compare with the Scratch version: same logic, different words.)
3. **Enemies** - things that chase you, lives, game over.
4. **Make it yours** - your own graphics and sounds.
5. **Levels** - make it get harder.
6. **Arcade day** - everyone plays everyone else's games.

**Stretch goals:** high score table; two-player mode; rewrite one of your old Scratch games in Python.

**Why it fits us:** natural next step after Scratch or the Microbit Blocks to Python course. Text coding with fast feedback is rare, Pygame Zero gets it.


## How Does AI Learn?
Train your own AI to recognise things, in the browser, in minutes. No coding needed to start, so it works for the youngest kids too, and then you plug it into Scratch.

**Ages:** 8+

**Kit:** Laptops with webcams. [Teachable Machine](https://teachablemachine.withgoogle.com/) (browser, no account needed to try). [Machine Learning for Kids](https://machinelearningforkids.co.uk/) connects models to Scratch.

**Shape:**
1. **Teach it to see** - train a model to tell thumbs up from thumbs down. Fast feedback: it works in 5 minutes.
2. **Fool it** - what makes it get things wrong? Bad lighting, different people, hats... What does that tell us about the data?
3. **Sounds and poses** - train on sounds (clap vs click) or body poses.
4. **Plug it into Scratch** - a Scratch game you control with gestures.
5. **Build something** - rock paper scissors against the computer, a sorting game, a sign language spotter.
6. **Show and tell** - and a chat about where AI gets used, and when it gets things wrong (fairness, bias, who's in the training data).

**Stretch goals:** train a model on your own drawings; find something it's really bad at and explain why.

**Why it fits us:** fast feedback, works for any age, and it's the gentle first step towards the fart drone's "is this person old and grumpy?" model.

**Note:** webcams and kids' faces - check with safeguarding. Teachable Machine runs in the browser and doesn't need to upload images, but we should make sure families know what we're doing.


## Codebreakers: Secret Messages
Ciphers, codes and code breaking. Starts on paper, ends with code. Links nicely to Bletchley Park and why the Butlerian Jihad worries about AI breaking encryption.

**Ages:** 9+

**Kit:** Paper and pencils, cipher wheels (print and cut out), laptops with Scratch or Python.

**Shape:**
1. **Caesar cipher** - on paper with a cipher wheel. Send a secret message to a friend. Then crack someone else's.
2. **Make the computer do it** - a Caesar encoder in Scratch (or Python for the keen ones).
3. **Breaking codes** - letter frequency. Why is 'E' a giveaway? Make the computer count letters.
4. **Better codes** - keyword ciphers, Vigenère. Harder to crack.
5. **Passwords** - why "password123" is bad, how long a computer takes to guess passwords.
6. **Code challenge** - teams set and solve each other's puzzles.

**Stretch goals:** research Enigma and Alan Turing; make a cipher nobody in the class can crack; find out what the padlock in your browser means.

**Why it fits us:** half unplugged, so it survives WiFi failure. Great for kids who love puzzles (and googolplexes).


## Raspberry Pi Pico Electronics
For after the micro:bit courses: real electronics with a real microcontroller, coded in MicroPython. We already have Picos in the cupboard.

**Ages:** 11+

**Kit:** Raspberry Pi Picos (W if we want WiFi), breadboards, LEDs, resistors, buttons, buzzers, a few sensors. Laptops with [Thonny](https://thonny.org/). Raspberry Pi have [Pico projects](https://projects.raspberrypi.org/en/pathways/pico-intro) to follow.

**Shape:**
1. **Blink** - the on-board LED, then one on a breadboard. Change the speed.
2. **Traffic lights** - three LEDs and a button (familiar from the micro:bit course, now with more wiring).
3. **Make noise** - buzzer tunes, a reaction game.
4. **Sensors** - temperature, light, motion. Print readings, react to them.
5. **Build a gadget** - a burglar alarm, a plant watering reminder, a night light.
6. **Show and tell** - families test the gadgets at pick-up.

**Stretch goals:** a Pico W that shows readings on your phone; an OLED screen; a weather station (hello, Gatchaman project list).

**Why it fits us:** natural next step from micro:bit (especially after [micro:bit Inventors](#microbit-inventors-a-whole-course-on-the-breadboard)), uses kit we already have, and feeds straight into the Gatchaman project groups.


## Make a Real Game in Godot
The engine plenty of indie games on Steam are made with. Free, runs on most laptops, and has its own simple scripting language (GDScript, which looks a lot like Python).

**Ages:** 12+

**Kit:** Laptops that can run [Godot](https://godotengine.org/) (most can for 2D, but check the school ones). Needs installing. Probably best with saved projects between weeks, so checkpoints are a must.

**Shape:**
1. **Something on screen** - a character you can move. Godot's editor is a lot to take in, so keep it to just this.
2. **Physics** - jump, fall, land on platforms.
3. **Collect and score** - coins, a score on screen.
4. **Enemies and danger** - things that hurt you, restarting.
5. **Make it yours** - art, sound, level design.
6. **Play day** - everyone plays everyone's games.

**Stretch goals:** a second level; a title screen; export it to play in a browser.

**Why it fits us:** a big "this is what real game devs use" moment. But it's the least fast-feedback course here (lots of editor to learn), so probably only for kids who've done Python Games or similar. Maybe better as a Gatchaman project than a whole-class course.


# What next?
Pick one or two to plan properly. Suggestion: **Make Music with Code** (fast feedback, no installs, works for any age, different crowd from the game kids) and **8-Bit Retro Coding** (because, well, obviously) would be the most fun to try first, with **Vibe Coding** once we've worked out the age limits and safeguarding.
