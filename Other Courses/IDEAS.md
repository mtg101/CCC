# Other Course Ideas
Scratch is a great start, but some kids have already outgrown it, and some will never get excited about cats and sprites. So here's a menu of other 6-week courses we could run.

Where planning has got to across all courses: [PLAN.md](../PLAN.md).

None of these are fully planned. Each one is a sketch: who it's for, what kit we need, and a rough shape for the 6 weeks. If one gets picked, it gets its own folder with a proper plan.

Courses already being planned elsewhere:
- **Intro Scratch Course** - the reusable intro course from [learnings](../Scratch%202026-11/learnings.md), see [Intro Scratch Course](../Intro%20Scratch%20Course/)
- **micro:bits: Blocks to Python** - the intro: blocks, sensors, radio in pairs, a fruit piano and light strips on crocodile clips, then the move to Python, ending in MicroPython, see [micro:bits: Blocks to Python](../Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md)
- **micro:bits: micro:bit to Pico** (a plan, not a course yet) - real circuits on a breadboard with the micro:bit, the same on a Raspberry Pi Pico, then a colour screen and a first look at C, see [micro:bits: micro:bit to Pico](../Microbit/2%20-%20Microbits%20-%20Microbit%20to%20Pico/README.md)

Concepts: bigger ideas with their own notes, not yet courses:
- **Science Ninja Team Gatchaman** - project groups, see [CONCEPT](Science%20Ninja%20Team%20Gatchaman/CONCEPT.md). Robots might be its first trial (an idea from Python Hackers, whose robot weeks are parked): two project teams of 6, one robot each, each picking its own project (a self-driving car, a robot pet, a guard dog, a maze solver), with a facilitator and a younger assistant per team.
- **Butlerian Jihad** - off-grid mesh networks, see [CONCEPT](Butlerian%20Jihad/CONCEPT.md)

Sketched as courses, in their own folders:
- **Vibe Coding and Proper Development** - the six weeks sketched from the idea below, see [README](Vibe%20Coding%20and%20Proper%20Development/README.md)


# Rules every course has to follow
From [learnings.md](../Scratch%202026-11/learnings.md), any course on this list needs:
- **Fast feedback** - something visibly working in the first 10 minutes of every class. No "keep following the instructions, you'll see later..."
- **A goal and stretch goals** - a simple thing everyone can do, then more for those who find it too easy. Every class is a mixed-ability class, whatever it says on the label.
- **Students in charge of the code** - every class ends with "so what could you change?" and the answer should be about the code, not just the pictures.
- **Works with a trickle of arrivals** - 30-second intro, not a 3-minute speech. Same class template every week.
- **Doesn't need accounts or saving between weeks** - or if it does, we have checkpoints ready so nobody starts from scratch (lowercase).
- **Works when the school WiFi doesn't** - or at least has a plan B.


# At a glance

**My ideas**

| Course | Ages (rough) | Kit | Needs installs? | Good after |
|---|---|---|---|---|
| [Vibe Coding and Proper Development](#vibe-coding-and-proper-development) | 11+ | Laptops, AI tool, GitHub (13+); at home, an adult with a paid Claude (18+) | No, browser | Scratch |
| [8-Bit Retro Coding](#8-bit-retro-coding-zx-spectrum--c64) | 11+ | Laptops, browser emulators | No (optional) | Scratch, any text coding |
| [Simple Rules, Big Surprises](#simple-rules-big-surprises) | 10+ | micro:bits, OLED screens, laptops | No, browser | micro:bits: micro:bit to Pico |

**Other suggestions**

| Course | Ages (rough) | Kit | Needs installs? | Good after |
|---|---|---|---|---|
| [Make Music with Code](#make-music-with-code) | 9+ | Laptops, headphones | No, browser | Nothing needed |
| [Make Your Own Website](#make-your-own-website) | 10+ | Laptops | No, browser | Scratch |
| [Python Games](#python-games-with-pygame-zero) | 10+ | Laptops | Yes | Scratch or micro:bits: Blocks to Python |
| [How Does AI Learn?](#how-does-ai-learn) | 8+ | Laptops with webcams | No, browser | Nothing needed |
| [Codebreakers](#codebreakers-secret-messages) | 9+ | Paper, laptops | No | Scratch |
| [Pico Electronics](#raspberry-pi-pico-electronics) | 11+ | 10 Pico kits (in the cupboard) | Yes | micro:bit courses |
| [Make a Real Game in Godot](#make-a-real-game-in-godot) | 12+ | Decent laptops | Yes | Python Games |

Ages are a guess. As we learned: kids (and families) don't really know their level, so treat these as "who it's aimed at" rather than a door policy.


# My ideas
The ones I actually want to run.


## Vibe Coding and Proper Development
> **Now a course sketch, in [its own folder](Vibe%20Coding%20and%20Proper%20Development/README.md):** what it is, what it costs families, and the six weeks. What's left here is the bank of ideas the course draws on: examples to show, tips for using AI well, the three amigos' questions, and developer tools.

**Show them what one person can do.** Start the course with real examples made by an ordinary person (me!) vibe coding in my spare time, not a tech company. Show KTBT and WAISAD as **short videos**: both run their AIs on a gaming PC's graphics card, so they won't run on the club laptops. Techno:bit runs in a browser, so show it live.
- **[KTBT: Korean Tent Bar Tropes](https://github.com/mtg101/KTBT)**: a game made in a week off work, vibe coding with Claude, with AIs running on my own PC. You play the TV producer filming a night in a Korean street bar.
  - **Be open about how it's made.** Almost all of it is AI: Claude wrote the code, a local AI invents and voices every character and writes what they say, and a local image AI draws their faces. Say so up front, and talk about it: what did the person do, and what did the AIs do? (Deciding what the game is, what makes it fun, and checking every change: the three amigos below.)
  - **Content warning: it's set in a bar.** Characters drink soju, get tipsy (their voices wobble), and talk about grown-up things like break-ups and quitting jobs. And because an AI writes the conversations live, nobody knows exactly what it'll say. So pick the video clips carefully, watch them all the way through first, and say up front that it's a bar, it's for grown-ups, and the AI wrote the words.
- **[WAISAD: When All Is Said and Done](https://github.com/mtg101/WAISAD)**: you describe a journey ("the road winds down to a river") and a 3D world builds itself round the next corner.
- **[Techno:bit](https://github.com/mtg101/Techno-bit)**: the tracker web page and micro:bit player our micro:bit course uses.

The point isn't "look how clever"; it's "one person, no team, no budget: you could do this too".

**It's not just games: get it to build you tools.** Some of the most useful things you can vibe code are little assistants for your own projects, made in a minute and thrown away after:
- *"Make me a webpage with the different versions of the sounds on it, so I can compare them."*
- *"Show me graphs comparing how gravity works on different planets."* Then use them to make your game's jump feel right on the Moon or on Jupiter.
- *"Make me a page with sliders for jump height and speed, so I can try them out before I change my game."*

Good in any week: when a student is stuck choosing between two things, the answer is often "get the AI to build you something to compare them".

**The art of asking what to ask.** When you're stuck on how to ask the AI for something complicated, ask the AI. If you're happy to trust it on Python, or on Raspberry Pi Picos, remember it's also an expert on something else: using AIs. It knows what a good request looks like, what it needs to be told, and how to break a big job into steps. So you don't need the perfect request; you need to say what you want and what you don't know:
- *"I want to make this OLED screen on my Pico go as fast as possible for animations, but I don't know how to check how fast it's going. How should I ask you to write me some Python that tries different ways of drawing, times each one, and gives me a slideshow of what you found?"*
- Simpler, for class: *"I want my game to feel more fun, but I don't know what to change. What should I ask you?"*

The AI answers with a better request (or a few questions back), and you check it says what you meant before you send it. You're still in charge: you decide what you want and whether the answer makes sense. The AI just helps you put it into words. Good for week 4 (saying exactly what you mean), and any time a student says "I don't know what to ask".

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
  - **Version control:** save a copy that works before every change, so you can go back. (The commits, branches and pull requests in this course.)
- **Tester:** ask *"What could go wrong with this? Give me a checklist to test it."* Then **try it yourself**: an AI checking its own work tends to say it's fine.

In class this can be a game: in threes, each student wears one hat for a change (asks the product, developer or tester questions), then the hats move round. Week 3 is the tester's week, week 4 the product's.

**Will it fit in an hour? Waiting for the AI.** On a big project, one AI fix can take 15-20 minutes. That kills a 1-hour class: after late arrivals (~10 min) and reviewing pull requests (~10 min) there are about 40 minutes of making. At ~1 minute per change that's 15-20 goes at ask, check, ask again. At 15 minutes it's 2 goes, which is the "keep going, you'll see it later" problem from the [2026 learnings](../Scratch%202026-11/learnings.md), only worse.

How long the AI takes depends on how big the project is and how much the AI does each time. So:
- **Rule of thumb: if one change takes more than ~2 minutes, the project or the tool is wrong for class.**
- **Keep each week's project tiny.** One HTML page, a few hundred lines.
- **Every week starts from the class game as it was merged.** The teacher only merges what works, so week 3 doesn't depend on any team's week 2 having worked, and latecomers and students who missed a week can still join in.
- **Tests run on GitHub, not in the AI chat.** Before asking for a change, the tester writes what they'll check ("click the target, score goes up by exactly 1"); those checks become automated tests that GitHub runs on the pull request, so they don't slow the AI down.
- **Give students something to do while the AI works.** Before pressing go, write down what you expect to change. While it runs, the tester writes the checks and product writes the next ticket (the three amigos' hats).
- **Pick fast over clever.** A coding agent (we recommend Claude Code: see the course) on a small project, with short requests. Don't let it run long jobs in class: the tests run on GitHub.
- **Watch out for a queue.** If one assistant drives the AI for the whole class, students wait for each other's changes as well as for the AI. Aim for one adult assistant per table of two teams.

**Before committing:** do a timed dry run at home. Build the class game through the six weeks with Claude Code, as we'd use it in class, and time each change. If most come back in under 2 minutes, it works in an hour. If not, the fix is smaller projects or a faster tool, not longer classes.

**Tools and tech stack:** the tools real developers use every day. Pick a few rather than all of them; each one should solve a problem the students have just hit.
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
- **Publishing it (e.g. GitHub Pages):** put the game on the real internet so families can play it on their phones at pick-up. Turns "come and see" into "here's my link".
- **Code review / pull requests:** your partner checks your change before it goes in. The same as reading a diff, but with a person saying "are you sure?"
- **Tests that run by themselves (CI):** every time you save to GitHub, the tests run and you get a green tick or a red cross. Stretch goal, and probably an assistant demo.
- **Issue tracker or to-do board:** write down bugs and ideas as tickets, then tick them off. Good for planning the own-project week.
- **Linting and formatting:** tools that tidy up the code and nag about likely mistakes. Handy for reading code someone else wrote.

**Kit catch:** VS Code and Docker need installing, but this course is meant to need only a browser. Options: assistants set the laptops up before the course; use browser versions instead (vscode.dev, or GitHub Codespaces, which gives VS Code and a container in the browser with nothing to install, but needs a GitHub account, so 13+); or show Docker as an assistant demo on the big screen rather than having every student run it.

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

## Simple Rules, Big Surprises
Complex things from simple rules: Conway's Game of Life, birds flocking, fractals, fireflies flashing in time. A few lines of code, and out comes something that looks alive. One of our students loves the Game of Life (it's why our OLED breadboard demo runs it), and the googolplex crowd from [Gatchaman](Science%20Ninja%20Team%20Gatchaman/CONCEPT.md) were just as excited about fractals.

**Ages:** 10+

**Kit:** micro:bits (we have them), the [micro:bit to Pico](../Microbit/2%20-%20Microbits%20-%20Microbit%20to%20Pico/README.md) kit boxes for the OLED screens, and laptops. Flocking and fractal trees need a big, fast colour screen, so they'd be on the laptop (Python turtle, or Scratch).

**Shape:**
1. **Fireflies** - every micro:bit flashes, and nudges its timing when it hears a neighbour over radio. Twelve micro:bits slowly start flashing together across the room, with nobody in charge. MakeCode has a step-by-step [fireflies project](https://makecode.microbit.org/projects/fireflies).
2. **The Game of Life** - on the micro:bit's 25 lights first (it shows in the simulator), then on the OLED screen (micro:bit to Pico's [Week 2 big challenge](../Microbit/2%20-%20Microbits%20-%20Microbit%20to%20Pico/week_2.md)). Hunt for patterns that wobble, crawl or never die.
3. **Patterns from one row** - Langton's ant, and a one-row pattern machine (Rule 30: each new row comes from the row above, by one rule). A handful of lines each, with very surprising results.
4. **The chaos game** - "jump halfway to a random corner, draw a dot, repeat", and a Sierpinski triangle slowly appears on the screen. The slow drawing is part of the fun.
5. **Fractal trees** - a function that calls itself, drawing a tree out of smaller trees (laptop).
6. **Flocking** - birds that each follow three rules (don't crash, keep up, stay close) and make a flock (laptop; the Scratch library's "Swarms, Schools, and Flocks" tutorial, or Python).

**Stretch goals:** invent your own Life rules; a Mandelbrot set drawn dot by dot; fireflies with different flash speeds.

**Why it fits us:** fast, surprising feedback ("I didn't tell it to do that!"), and the rules are tiny, so everyone can change them. It mixes micro:bit and laptop, and Week 1 is a whole-class thing that's nothing like a normal lesson. **Started already:** the Game of Life is the big challenge in micro:bit to Pico's Week 2.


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

**Why it fits us:** natural next step after Scratch or micro:bits: Blocks to Python. Text coding with fast feedback is rare, Pygame Zero gets it.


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
For after the micro:bit courses: real electronics with a real microcontroller, coded in MicroPython. We already have **10 Pico kits** in the cupboard (Pico, breadboard, wires, LEDs, resistors: see [CUPBOARD.md](../CUPBOARD.md)).

**1 January 2027: this is now planned as the second half of [micro:bits: micro:bit to Pico](../Microbit/2%20-%20Microbits%20-%20Microbit%20to%20Pico/README.md),** the follow-on to Blocks to Python (Python Hackers until then): two weeks of breadboard circuits on the micro:bit, two building them again on the Pico, then a colour screen and a first look at C. The notes below are the older, stand-alone idea, kept for what that course doesn't cover (sound, sensors, a gadget of your own). See [PLAN](../PLAN.md#microbit-2-microbit-to-pico).

**Ages:** 11+

**Kit:** Raspberry Pi Picos (ours aren't the W, so no WiFi: we'd buy Pico Ws for that), breadboards, LEDs, resistors, buttons, buzzers, a few sensors. Laptops with [Thonny](https://thonny.org/) (but nothing can be installed on the school's laptops, decided 1 January 2027: a web editor, or the club's Raspberry Pis). Raspberry Pi have [Pico projects](https://projects.raspberrypi.org/en/pathways/pico-intro) to follow.

**Shape:**
1. **Blink** - the on-board LED, then one on a breadboard. Change the speed.
2. **Traffic lights** - three LEDs and a button (familiar from the micro:bit course, now with more wiring).
3. **Make noise** - buzzer tunes, a doorbell.
4. **Sensors** - temperature, light, motion. Print readings, react to them.
5. **Build a gadget** - a burglar alarm, a plant watering reminder, a night light.
6. **Show your family** - families test the gadgets at pick-up.

**Stretch goals:** a Pico W that shows readings on your phone; an OLED screen; a weather station (hello, Gatchaman project list).

**Why it fits us:** natural next step from micro:bit (especially after [micro:bit to Pico](../Microbit/2%20-%20Microbits%20-%20Microbit%20to%20Pico/README.md), which ends on it), uses kit we already have, and feeds straight into the Gatchaman project groups.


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
Pick one or two to plan properly. Suggestion: **Make Music with Code** (fast feedback, no installs, works for any age, different crowd from the game kids) and **8-Bit Retro Coding** (because, well, obviously) would be the most fun to try first, with **Vibe Coding and Proper Development** once we've worked out the age limits and safeguarding.
