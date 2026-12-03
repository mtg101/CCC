# Intro Scratch Course: Lesson Library
Lessons that fit our [weekly template](teacher_guide.md#each-week). Pick any 6 to make your own course, or use the [example course](example_course.md).

Each lesson has everything a teacher and assistants need on the day: the tutorial link, an arrival line, **Change it** questions, **Stretch** goals and a **Too easy?** option for students who've done lots of Scratch.

Back to: [Teacher's guide](teacher_guide.md) · [Assistant's guide](assistant_guide.md) · [README](README.md)

# What makes a good intro lesson
Why the lessons here were picked, and how to judge a new one if you want to pick your own. It all comes from the [2026 learnings](../Scratch%202026-11/learnings.md).

## Must have
A tutorial goes in the library only if it has all of these:
- **Fast feedback:** something visibly works within the first few steps (about 5 minutes). No 20 minutes of setting up before anything happens.
- **Fits in an hour:** most students can reach the goal in about 40 minutes, leaving time for late arrivals and showing their family at the end.
- **Standalone:** doesn't need last week's project, an earlier tutorial in a series, or a Scratch account.
- **Room to change it:** there are numbers and blocks students can change to make it do something different, not just swap the pictures and sounds.
- **More for those who want it:** we can think of Change it questions, Stretch goals and a Too easy? version.
- **Runs on the club laptops:** in the browser, with no installs and no extra kit (webcam, micro:bit, etc.) unless we've planned for it.
- **Still online:** links move. Each lesson says when it was last checked.

## Good signs
> ⭐ **Strongly preferred: instructions and Scratch on one screen.**
> - **What it is:** Raspberry Pi's newer projects (their names start with `editor-`) open in their own built-in Scratch editor, with the instructions alongside and the starter project already loaded.
> - **Why it matters:** on the club laptops, tabbing back and forth between the instructions and Scratch is a real pain for students.
> - **Example:** [Boat Race, new style](https://projects.raspberrypi.org/en/projects/editor-boat-race). Compare the [old style](https://projects.raspberrypi.org/en/projects/boat-race), with the instructions on their own page and Scratch in another tab (it's gone from Raspberry Pi's project list, so that link may stop working).
> - **Pick these** over the older style whenever there's a choice.

Other good signs:
- **One new idea**, and it's obvious which one (see [the ideas](#the-ideas-a-course-covers) below).
- **Short, clear steps** a beginner can read, with pictures of the blocks.
- **A theme lots of students will enjoy** (games, music, animals, space, sport), not just one group.
- **Something to show their family** at the end.

## Warning signs
Why some tutorials don't make it:
- **Lots of setup before anything moves:** drawing backgrounds, centring sprites, copying scripts between sprites, broadcasts that only pay off later. This is the "keep following the instructions, you'll see later..." problem we had with the jumping game in [our first course](../Scratch%202026-11/learnings.md) and with Nature Rover.
- **Part of a series** that relies on the previous project.
- **Mostly drawing or picking costumes**, with not much code.
- **Needs an account** to save partway through.

## Gotchas: looks simple, isn't
Some projects sound easy ("walk through a forest") but need something Scratch can't do simply, so they turn into lots of fiddly, easy-to-get-wrong steps before the student sees anything. Watch for these when you check a tutorial:
- **Scrolling backgrounds.** The classic. In Scratch, backdrops can't move. So to scroll you have to:
  1. make a backdrop and edit it;
  2. copy it and paste it into a new **sprite**;
  3. make the main sprite **broadcast** "left" and "right" when keys are pressed;
  4. make the background sprite receive those messages and work out how far to move;
  5. do more maths so it **wraps round** when it reaches the edge.

  That's a lot of steps, any of which can go wrong, before anything scrolls.
- **Jumping and gravity.** Getting a sprite to jump and land needs centring sprites, broadcasts and a fair bit of setup first. In our first course, even the best students only got as far as a basic jump.

A tutorial with a gotcha can still work if the **starter project already has the tricky bit built in**, so students start from the fun part. You can make one yourself (see [Making your own starter projects](#making-your-own-starter-projects) below). Otherwise, leave it out, or keep it for an advanced class.

Found another one? Add it here.

## Making your own starter projects
A starter project is a Scratch project that's partway through a tutorial. Two ways to use them:
- **A starter project that skips a gotcha.** Start the class from just after the fiddly step (for example, after "scroll the background"), so students start on the fun part.
- **Catch-up projects.** A student who missed a class or got stuck can open the project for the step they're on and carry on from there.

You'll need a Scratch account to share projects (Scratch asks you to confirm your email address before you can share).

### Sharing with students
Share each starter project on Scratch and give students the link (on the big screen, or in your course's handout). When they open it:
- **See inside** opens it in the editor. This works **without an account**, so every student can use it.
- **Remix** saves their own copy to their account, if they have one and are logged in.

Shared projects are public on Scratch, so give them a clear title (like "Boat Race: start from step 4") and nothing personal.

### By hand
1. Log in to Scratch and open the tutorial's starter project.
2. Follow the tutorial yourself, up to the end of the step you want to start from.
3. Play it and check it works.
4. Give it a clear title, click **Share**, and copy the link.
5. Want one for another step? **File > Save as a copy**, carry on to the end of the next step, and share that one too.

### With Claude Code (optional shortcut)
*Only if you use [Claude Code](https://claude.com/claude-code).* This repo has a skill, **scratch-checkpoints** (in [.claude/skills/scratch-checkpoints](../.claude/skills/scratch-checkpoints/README.md)), that does the above for you. Give it a Raspberry Pi Foundation Scratch tutorial and it builds one Scratch file (a **.sb3**) for each step, and tests every file by playing it in the real Scratch engine.
1. Open this repo in Claude Code. The first time, set the skill up: install Python and Node (see [Installing Python and Node](#installing-python-and-node) below), then run `npm install` and `npx playwright-core install chromium` in the skill's folder (or ask Claude to).
2. Ask Claude something like: *"Make checkpoint files for https://projects.raspberrypi.org/en/projects/nature-rover"*.
3. Claude tells you where the files are, and anything in the tutorial that doesn't match its starter project.
4. Put the files you want on Scratch and share them (below).

#### Putting Claude's .sb3 files on Scratch
A .sb3 file is a whole Scratch project saved as one file on your computer. For each one:
1. Log in to Scratch and click **Create** to open the editor.
2. **File > Load from your computer**, and pick the .sb3 file.
3. Play it for a couple of minutes to check it works.
4. Give it a clear title, click **Share**, and copy the link for students (see [Sharing with students](#sharing-with-students)).

**Example: [Nature Rover](https://projects.raspberrypi.org/en/projects/nature-rover).** A classic scrolling background and broadcasts tutorial: students set up broadcasts for the arrow keys and do the scrolling maths before they get to the fun part, collecting samples. The skill builds a file for every step, so you can start the class from the project just after the scrolling steps, with the rover already driving and the scenery already scrolling.

It only works for Raspberry Pi Foundation tutorials (projects.raspberrypi.org).

#### Installing Python and Node
The skill needs two free programs on your computer. You only do this once.
- **Python** (version 3) runs the part that builds the Scratch files.
- **Node** (version 18 or later) runs the part that tests them in the real Scratch engine. Node is a way of running JavaScript outside a web browser.

**Windows**
1. **Python:** go to https://www.python.org/downloads/ and click the big "Download Python" button. Run the installer, and **tick "Add python.exe to PATH"** at the bottom of the first screen before clicking Install.
2. **Node:** go to https://nodejs.org/ and download the **LTS** version (LTS means "long-term support": the steady one). Run the installer and accept the defaults.

**Mac**
1. **Python:** go to https://www.python.org/downloads/ and download the macOS installer. Run it.
2. **Node:** go to https://nodejs.org/ and download the **LTS** version. Run the installer.

**Linux** (Ubuntu, Debian, Raspberry Pi OS)
1. **Python:** usually already installed. If not: `sudo apt install python3`
2. **Node:** the version in `apt` is often too old, so use **nvm** (Node Version Manager) instead. In a terminal:
   ```
   curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.1/install.sh | bash
   ```
   Close and reopen the terminal, then: `nvm install --lts`
3. **Chromium** (for testing) may need extra system libraries on Linux. If the tests won't start, run `npx playwright-core install-deps chromium` in the skill's folder.

**Check it worked:** close and reopen your terminal (or VS Code), then type:
```
python --version
node --version
```
(on a Mac or Linux, use `python3 --version`). You should see something like `Python 3.13.1` and `v22.11.0`. Any Python 3 is fine; Node needs to start with v18 or higher.

**Stuck?** Ask Claude Code: *"Check whether Python and Node are installed, and help me install them if not."*

**However you make them, play each starter project for a couple of minutes** before giving it to students.

## The ideas a course covers
Each lesson in a course should bring one new idea, building up over the 6 weeks. We want **at least 2 lessons for each idea** in the library, so teachers have a real choice.

| Idea | Scratch blocks | Lessons in the library |
|---|---|---|
| Click something and it happens | Events ("when this sprite clicked"), sounds, looks | [Ghostbusters](#ghostbusters), [Rock Band](#rock-band), [Space Talk](#space-talk), [Balloons](#balloons), [Stress Ball](#stress-ball), [Ada's Poetry Generator](#adas-poetry-generator) |
| Things move on their own, and keep going | Motion, "forever" and "repeat" loops | [Lost in Space](#lost-in-space), [Butterfly Garden](#butterfly-garden) |
| Follow the mouse, notice what you bump into | "point towards", "touching" | [Boat Race](#boat-race), [Paint Box](#paint-box) |
| Keyboard controls, scores and game rules | "when key pressed", variables | [Beat the Goalie](#beat-the-goalie), [Archery](#archery), [Scratch Cat Goes Skiing](#scratch-cat-goes-skiing), [Synchronised Swimming](#synchronised-swimming), [Create Your Own World](#create-your-own-world) |
| Ask a question, do different things depending on the answer | "ask and wait", "if... else" | [Chatbot](#chatbot), [Brain Game](#brain-game) |
| Your own project | Anything so far | [Make Your Own](#make-your-own) |

**Later ideas**, for Too easy? options or an advanced class: clones (lots of copies of a sprite), broadcasts (sprites sending each other messages), the pen (drawing), lists, and making your own blocks. [Broadcasting Spells](#broadcasting-spells) is the friendliest way in to broadcasts. [Drum Star](#drum-star) (a clicker game with scores and unlocks) suits a later week, once students know variables.

## Checking a candidate
When you try a tutorial, write down:
- **Minutes until something works** (time yourself from a blank screen).
- **The one new idea** it brings, from the table above.
- **Any warning signs or gotchas.**
- **Any essential instructions hidden behind a "+"**, and any mistakes in the tutorial itself.
- **One Change it, one Stretch and one Too easy?** idea. If you can't think of these, it probably isn't a good lesson for us.

If it passes, write it up in [the lessons](#the-lessons) below and add it to the ideas table. If it doesn't, add it to [Checked, not in the library](#checked-not-in-the-library) with the reason, so nobody checks it again.

# The lessons

| Lesson | Idea | Level | Instructions | Last checked |
|---|---|---|---|---|
| [Ghostbusters](#ghostbusters) | Click | First week | Separate tab | Dec 2026 (read) |
| [Rock Band](#rock-band) | Click | First week | Separate tab | Dec 2026 (read) |
| [Space Talk](#space-talk) | Click | First week | Separate tab | Dec 2026 (read) |
| [Stress Ball](#stress-ball) | Click | First week | Separate tab | Dec 2026 (read) |
| [Ada's Poetry Generator](#adas-poetry-generator) | Click, then lists | Beginner | Separate tab | Dec 2026 (read) |
| [Balloons](#balloons) | Click, then moving | Beginner | Separate tab | Dec 2026 (read) |
| [Butterfly Garden](#butterfly-garden) | Moving, loops | First week | Separate tab | Dec 2026 (read) |
| [Lost in Space](#lost-in-space) | Moving, loops | Beginner | Separate tab | Dec 2026 (read) |
| [Boat Race](#boat-race) | Mouse, touching | Beginner | **One screen** | Dec 2026 (read) |
| [Paint Box](#paint-box) | Mouse | Beginner | Separate tab | Dec 2026 (read) |
| [Archery](#archery) | Keyboard, scores | Beginner | Separate tab | Dec 2026 (read) |
| [Beat the Goalie](#beat-the-goalie) | Keyboard, scores, rules | Beginner | Separate tab | Dec 2026 (read) |
| [Create Your Own World](#create-your-own-world) | Keyboard, game rules | Beginner | Separate tab | Dec 2026 (read) |
| [Scratch Cat Goes Skiing](#scratch-cat-goes-skiing) | Keyboard, scores, rules | Beginner | Separate tab | Dec 2026 (read) |
| [Synchronised Swimming](#synchronised-swimming) | Keyboard, loops | Beginner | Separate tab | Dec 2026 (read) |
| [Chatbot](#chatbot) | Ask, if/else | Beginner | Separate tab | Dec 2026 (read) |
| [Brain Game](#brain-game) | Ask, if/else, timer | Later week | Separate tab | Dec 2026 (read) |
| [Make Your Own](#make-your-own) | Everything | Last week | n/a | n/a |
| [Broadcasting Spells](#broadcasting-spells) | Later idea: broadcasts | Later week | Separate tab | Dec 2026 (read) |
| [Drum Star](#drum-star) | Later idea: variables, scores, unlocks | Later week | Separate tab | Dec 2026 (read) |

- The table is sorted by idea, in the order a course covers them (see [the ideas](#the-ideas-a-course-covers)), then by level, then by name.
- **Level** is a rough guide. "First week" means it's gentle enough for students who have never used Scratch. "Later week" means it builds on earlier ideas.
- **Instructions:** "One screen" means the instructions sit next to Scratch (see [Good signs](#good-signs)); "Separate tab" means students switch between the tutorial and Scratch.
- **Last checked:** "Dec 2026 (read)" means we read the whole tutorial in December 2026 but haven't played it through on the club laptops yet. Change it to the month you play it.
- None of these need a Scratch account.

To add a lesson: copy an entry below, fill in every heading, and add it to both tables.

# Checked, not in the library
Tutorials we read through in December 2026 that didn't make it, and why. Links are all `https://projects.raspberrypi.org/en/projects/` plus the name in brackets.

**Maybe: could work with changes, or later in a course**
- **Neil the Seal** (`editor-neil-the-seal`, one screen): 21 steps, 2+ sessions, with costume drawing, clones and broadcasts. Steps 1-3 on their own (moving Neil with the arrow keys) are a great 15-minute keyboard warm-up.
- **Dino Jump** (`editor-dino-jump`, one screen): empty starter (students pick sprites first), and clones are the main idea. The jump is two glides, not real gravity, so it's fine. Only just fits 40 minutes; better as a later week.
- **Flappy Parrot** (`flappy-parrot`): the gravity is simple, but students draw the pipes before anything moves, and clones are central. Good with a starter project that has the pipes already drawn.
- **Silly Eyes** (`silly-eyes`): 10-15 minutes of drawing and centring an eyeball before any code, and the key code is hidden behind a "+". Good if assistants give out a ready-made eyeball.
- **Flower Generator** (`flower-generator`): the petal has to be centred exactly, and custom blocks with inputs are too much for a first lesson. A cut-down version (stamp loop, then 100 random flowers) would be good.
- **Serene Scene** (`serene-scene`): sliders are a nice first look at variables, but the slider-range dialog trips beginners and everything starts at 0. A middle week, not week 1.
- **Snowball Fight** (`snowball-fight`): the hold-to-throw logic and one long script are harder than they look.
- **Save the Shark** (`save-the-shark`): clones are central, the code listings miss the ends of blocks, and step 5 has a broken "Rename this" instruction.
- **Sprint!** (`sprint`): the first real play is about 15 minutes in, and `repeat until distance = 100` never ends if students change the step size (a natural Change it). Better as a second keyboard lesson.
- **Catch the Dots** (`catch-the-dots`): clones, a list and "touching color" all arrive in one step.
- **Username Generator** (`username-generator`): nothing happens until one long nested block is built, and there's little to change. A quick add-on rather than a lesson.
- **Next Customer Please** (`next-customer-please`): lots of choosing and designing before any code, and step 4 uses a `name` variable that's never created.
- **Clone Wars** (`clone-wars`): great keyboard start, but clones and broadcasts arrive in step 3 and the full game is 2 sessions. Kept as a Too easy? option.

**No**
- **Boat Race, old style** (`boat-race`): retired by Raspberry Pi. Use the new [Boat Race](#boat-race).
- **Dishwasher Simulator** (`editor-dishwasher-sim`): 29 steps, 2-3 sessions, with variables, a list and broadcasts set up before anything moves.
- **Dodgeball** (`dodgeball`): the jumping gotcha. Platforms and ladders rely on "touching color", the character gets stuck, and it takes 60+ minutes.
- **Swarms, Schools, and Flocks** (`swarms-schools-flocks`): starts with a scrolling background, hides nearly all its code behind "+" sections, and has a bug in step 4.
- **Memory** (`memory`): drawing first, then lists, broadcasts and the Music extension, a bug in step 6, and too long.
- **Nature Rover** (`nature-rover`): the scrolling gotcha (see [Gotchas](#gotchas-looks-simple-isnt)). Fine with a starter project from after the scrolling steps.

**Left out without reading:** projects needing a Raspberry Pi and electronics, a webcam (Chomp the cheese, Grow a tree, Count the creatures), a microphone (Fish food), or machine learning (Doodle detector, Did you like it?).

# Still to check
- [ ] The other Raspberry Pi Scratch projects we didn't shortlist: https://projects.raspberrypi.org/en/technology/scratch. Look out for new **one screen** (`editor-`) projects: Raspberry Pi seems to be converting projects to that style.
- [ ] Scratch's own tutorials: https://scratch.mit.edu/ideas
- [ ] Other sources (to find)

---

## Ghostbusters
**Making things happen when you click them.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/ghostbusters
- **Level:** First week
- **Fast feedback:** the ghost blinks on and off after 6 blocks, about 3-5 minutes in. Library sprites only, no drawing.
- **Goal:** a ghost that pops up in random places; click it to catch it, with a score and a 10-second timer.

### Arrival line
"Who you gonna call? We're making a game where you catch ghosts before time runs out!"

### Change it
- Change the "wait 1 seconds" blocks to 0.5. Or make them different from each other. What happens to the game?
- Change the timer from 10 to 5, or 30. Is it easier or harder?
- Can you make a ghost worth 2 points?

### Stretch
- Add a second sprite worth more points, or one that loses you points.
- Add a sound when you catch a ghost.
- Make the ghost a random size each time it appears.

### Too easy?
- Make the ghost wait a random time (pick random 0.3 to 1.5) and get faster as your score goes up. Finish with "Game over, you scored X".

### Watch out
- The timer script goes on the **Stage**, not the ghost. Show students how to select the Stage.
- It's short: fast finishers will need the Stretch and Too easy? ideas.
- The ghost can be hard to click on a small stage. Try full-screen mode.

---

## Rock Band
**Making things happen when you click them.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/rock-band
- **Level:** First week
- **Fast feedback:** click the drum and hear it after 2 blocks, about 5 minutes in.
- **Goal:** a stage with a drum and a singer that play sounds and change costume when clicked.

### Arrival line
"We're making a rock band! Click the instruments to play them."

### Change it
- Change the drum in the dropdown, and the "0.25 beats". What does 2 beats sound like?
- Can you make the singer sing a different sound?
- What happens if you swap the order of the blocks?

### Stretch
- Make the drum play when you press the space bar, so you can drum on the keyboard.
- Add another instrument with its own sound and costume change.

### Too easy?
- Build a whole band: each sprite plays a different note ("set instrument", "play note"). Can you play a tune?

### Watch out
- Uses the **Music** extension: students add it from the button at the bottom left.
- Step 6 has a little drawing ("singing" lines on a costume). Keep it quick.
- Skip the webcam and microphone ideas in the Challenge.

---

## Space Talk
**Making things happen when you click them.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/space-talk
- **Level:** First week
- **Fast feedback:** click a block and Pico says "Hello!", about 3-5 minutes in.
- **Goal:** three space characters that each react when clicked: talking, sounds, costume changes and colour changes.

### Arrival line
"We're making space aliens that talk and react when you click them."

### Change it
- Try different numbers from 1 to 200 in "set color effect to". What changes?
- Change "wait 0.5" to 0.25, or 2.
- Change what each character says.

### Stretch
- Give a new character an emote that mixes a sound, a costume change and a colour effect.

### Too easy?
- Make the characters talk to each other: when you click Pico, Pico says something and then Nano answers.

### Watch out
- Step 6 has a little paint-editor work (rotating Nano's arm). It has Undo.
- The "save" task assumes a Scratch account: students without one can skip it.

---

## Balloons
**Making things happen when you click them, and things that move on their own.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/balloons
- **Level:** Beginner
- **Fast feedback:** a balloon bounces round the stage after 5 blocks, about 3-5 minutes in.
- **Goal:** balloons that bounce around and pop when clicked, with a score.

### Arrival line
"We're making a balloon-popping game. How many can you pop?"

### Change it
- Change "move 1 steps" to 5. What happens?
- Change the numbers in "pick random". Where do balloons appear now?
- Make a pop worth more points.

### Stretch
- Make 20 balloons with clones (step 7). Can you pop them all?
- Add a 10-second timer (step 8).

### Too easy?
- Add a "bad" object, like a bat, that takes points away.

### Watch out
- Step 5 asks students to paint a "burst" costume. Keep it to a quick scribble.
- Step 5's code assumes students did the step 3 hint and the step 4 challenge (random colour and direction).
- If students do the clones, the score must be "for all sprites".

---

## Stress Ball
**Making things happen when you click them.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/stress-ball
- **Level:** First week
- **Fast feedback:** click the ball and it whirls, shrinks and boings.
- **Goal:** a stress ball with a face that squashes when you click it, then a second ball.

### Arrival line
"We're making a stress ball you can squash. Click it and see what happens!"

### Change it
- Change the -50 and the 100. What's the funniest squash?
- Try a different effect instead of whirl: fisheye, pixelate, ghost.

### Stretch
- Make the ball squash smoothly: repeat 5 times, change size by -10, then grow back.

### Too easy?
- Add a different stress toy (not a ball) with its own effect and sound.

### Watch out
- Step 2 is **drawing a face** before any code. Tell students to do the code first (step 3) and draw the face at the end, or keep the face very quick.
- The code itself is small: lean on Change it and Stretch.

---

## Ada's Poetry Generator
**Making things happen when you click them, and a first look at lists.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/poetry-generator
- **Level:** Beginner
- **Fast feedback:** click Ada and she says "Hello!" after 2 blocks, about 2-3 minutes in.
- **Goal:** click Ada's Analytical Engine and it shakes, beeps and makes up a random poem.

### Arrival line
"Ada Lovelace was the first computer programmer. Today we're making her computer write poems!"

### Change it
- Change the "I feel" or "by the" words in the poem.
- Change the shake: the "turn 5 degrees" and "wait 0.1". What happens?
- Add your own words to the lists.

### Stretch
- Put the player's name into the poem.

### Too easy?
- Make a different kind of generator with new lists: jokes, superhero names, dinner menus. Or ask how many poems to make and repeat that many times.

### Watch out
- Students type the words into 4 lists by hand, and the words are only shown in pictures. Slow typists will drag, so let them use fewer words.
- The same "item (pick random) of list" block is built 4 times: show them how to duplicate it.

---

## Lost in Space
**Making sprites move on their own.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/lost-in-space
- **Level:** Beginner
- **Fast feedback:** the rocket says "Let's go" and glides to the middle, about 8-10 minutes in.
- **Goal:** animate lots of things in space in different ways.

### Arrival line
"Today we make things move on their own, like in a cartoon or a game."

### Change it
- Change the number in "move" or "glide". Faster? Slower? Backwards?
- What happens if you change "turn 15 degrees" to something else?
- What if you take a block out of the "forever" loop and put it outside? Why does it act differently?

### Stretch
- Add another space object. What would float in space? How would it move?
- Add space music that plays while the scene animates.
- Make the rocket move until it touches Earth ("repeat until touching Earth") instead of counting steps.

### Too easy?
- Make an asteroid field where the asteroids bounce off the edges and off each other.

### Watch out
- Students rotate the rocket costume in the paint editor before the first code.
- Drawing the monkey's helmet (step 4) is fiddly: it can be skipped.
- Step 5 sets the rotation style with the direction dial. A "set rotation style" block is easier.
- The rocket keeps shrinking until "set size to 100%" is added. That's on purpose, and a good thing to ask about.

---

## Butterfly Garden
**Making sprites move on their own.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/butterfly-garden
- **Level:** First week
- **Fast feedback:** click a "move 10 steps" block and the butterfly moves, about 3 minutes in.
- **Goal:** a relaxing garden with butterflies flying in different patterns: side to side, diagonal, and in circles.

### Arrival line
"We're making a garden full of butterflies that fly by themselves."

### Change it
- Change "move 2" and "turn right 2". What happens with move 4, turn 1?
- Change the direction a butterfly starts in.

### Stretch
- Make a butterfly fly a wobbly path or a figure of eight.

### Too easy?
- Make a butterfly change colour or costume as it flies, or follow the mouse for a few seconds.

### Watch out
- Decorating the wings (step 4) is fiddly paint-editor work and can be skipped.
- Students must select the right sprite before adding code to it.

---

## Boat Race
**Following the mouse, and checking what you've bumped into.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/editor-boat-race (**one screen**: instructions and Scratch side by side, starter project already loaded)
- **Level:** Beginner
- **Fast feedback:** the boat follows the mouse after 6 blocks, about 3 minutes in.
- **Goal:** race the boat to the island without hitting the wooden walls (steps 1-7). The timer, boosters and spinning gate are extras.

### Arrival line
"Today's a racing game. Steer your boat with the mouse and don't crash!"

### Change it
- Change "move 1 steps" to 2 or 3. Is the race easier or harder?
- What happens when you hit a wall? Can you change it to something else (go back to the start, lose a life, make a noise)?
- Change the colour of the walls in the background. Does the game still work? Why not?

### Stretch
- Add a timer, and try to beat your best time (step 8).
- Add slime that slows the boat down, or sounds when you crash and win.
- Design a harder course, or a second level.

### Too easy?
- Make it a two-player race: one boat with the mouse, one with the arrow keys.

### Watch out
- Crashing and winning use **"touching color"**: students must pick the colours with the eyedropper (see the [common bugs](assistant_guide.md#common-bugs-to-check-first)).
- Step 3 is painting a crashed-boat costume: keep it quick.
- The spinning gate (step 11) needs painting, centring and an exact colour match. Treat it as optional.
- The boat freezes for 2 seconds after a crash. That's the "say" block, not a bug.

---

## Paint Box
**Following the mouse.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/paint-box
- **Level:** Beginner
- **Fast feedback:** the pencil follows the mouse after 3 blocks, about 2-3 minutes in. A few more blocks and you can draw.
- **Goal:** your own paint program, with coloured pencils, an eraser, a clear button and a pencil-width slider.

### Arrival line
"We're making our own paint program. What will you draw?"

### Change it
- Put a big number in "set pen size". What happens?
- Change the -120 in "mouse y > -120". What does it do?

### Stretch
- Add more colours, and keyboard shortcuts for each one.

### Too easy?
- Make a rainbow pen that changes colour as you draw, or a stamp brush.

### Watch out
- Uses the **Pen** extension.
- Setting the pen colour needs the eyedropper on the coloured square. Fiddly: assistants may need to show this.
- Uses broadcasts (simple ones that work straight away).
- The eraser only works on a white backdrop.

---

## Beat the Goalie
**Keyboard controls, scores, and games with rules.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/beat-the-goalie
- **Level:** Beginner
- **Fast feedback:** the football bounces along after 5 blocks, about 3-5 minutes in.
- **Goal:** shoot with the space bar, the goalie saves or you score, with a 30-second timer.

### Arrival line
"We're making a football game. You shoot, the computer's in goal. Can you beat it?"

### Change it
- Change "move 10 steps" to 20. What happens?
- Change the timer from 30 to 10.
- Change which keys do what.

### Stretch
- Make the goalie harder to beat.
- Add a cheer when you score a goal.
- Change the sport! Basketball? Hockey? Throwing snowballs?

### Too easy?
- Make it two-player: one person shoots, the other controls the goalie. Or control the ball with the keys instead of letting it bounce.

### Watch out
- **Essential code is hidden behind "+" hints**, especially the whole "Goal!" part in step 4. Assistants should know where it is.
- The goalie can't move until step 7, so the game is easy until then.
- Step 6 (score) gives the blocks but not where to put them.

---

## Archery
**Keyboard controls and scores.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/archery
- **Level:** Beginner
- **Fast feedback:** the crosshair glides around the target, about 5 minutes in.
- **Goal:** press space to shoot at a moving target, and score 200 for the yellow bullseye.

### Arrival line
"We're making an archery game. Can you hit the bullseye?"

### Change it
- Change the glide time from 0.5 to 0.2. Is it harder?
- Change "change size by -10" to -5.

### Stretch
- Score points for every ring (100 for blue, 50 for red) and add them up over several shots.

### Too easy?
- Give the player 5 arrows, then show "Game over" with their total.

### Watch out
- It's short (about 20-25 minutes to the goal), so the Stretch and Too easy? ideas fill the rest of the hour.
- Scoring uses **"touching color"**: students must pick the exact yellow with the eyedropper.
- The tutorial calls the sprite an "arrow", but it's a crosshair.
- Uses a broadcast in the very first script (it works straight away).

---

## Scratch Cat Goes Skiing
**Keyboard controls, scores, and games with rules.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/scratch-cat-goes-skiing
- **Level:** Beginner
- **Fast feedback:** the arrow keys steer the skier, about 5-8 minutes in.
- **Goal:** dodge obstacles coming up the slope, with a crash and a score.

### Arrival line
"We're making a skiing game. Dodge the trees!"

### Change it
- Change "glide 1 secs" to 0.5, or 2. How does the game change?
- What does "change x by 10" feel like compared with 20?

### Stretch
- Add a second obstacle with its own speed and points.

### Too easy?
- Make the obstacles speed up as the score goes up, or give the skier 3 lives.

### Watch out
- Students paint a snowy backdrop first. Keep it quick.
- "Crashing" uses "touching Tree2": students must pick **their own obstacle's name** in the dropdown.
- "Adding a score" says to make a separate script, then shows it inside the forever loop. Either works.

---

## Synchronised Swimming
**Keyboard controls and loops.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/synchronised-swimming
- **Level:** Beginner
- **Fast feedback:** the cat turns with the arrow keys after 4 blocks.
- **Goal:** a team of 6 swimmers that all move together with the arrow keys, and do a spinning routine on the space bar.

### Arrival line
"We're making a synchronised swimming team. They all copy each other!"

### Change it
- Change "repeat 6" and "turn 60" to 8 and 45, or 4 and 90. What happens to the team?
- Change the numbers in the space-bar routine.

### Stretch
- Make your own routine on another key, with loops inside loops.

### Too easy?
- Make each swimmer a different colour, or add a key that makes the team spread out and come back together.

### Watch out
- Uses **clones**, but only 2 blocks, and they pay off straight away.
- The "Changing costume" step leaves the cat facing the wrong way: skip it, or treat it as a puzzle.
- Painting the backdrop blue is optional.

---

## Create Your Own World
**Keyboard controls and game rules.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/create-your-own-world
- **Level:** Beginner
- **Fast feedback:** the arrow keys move the player after 5 blocks, about 3 minutes in. The starter has all the sprites, so there's no drawing.
- **Goal:** walk around a world of rooms with walls and doors (steps 2-4). Signs, people, coins and keys are extras.

### Arrival line
"We're making an adventure game. Explore your own world, room by room."

### Change it
- Change "move 4 steps" to 2, or 10. What happens at the walls?

### Stretch
- Make the treasure chest appear only in room 3 and say "Well done!".

### Too easy?
- Add an enemy, coins, or a key that opens a locked door. There are lots of steps to keep going with.

### Watch out
- Walls and doors use **"touching color"**: students must pick the exact colours with the eyedropper.
- **Essential code is in "+" hints**, especially the reset code in step 4.
- The room variable must be "for all sprites".
- It's flip-screen rooms, not scrolling, so no scrolling gotcha.

---

## Drum Star
**A clicker game with scores and unlocks.** Not a good first week: the first sound takes 10-15 minutes. For week 1, start with [Ghostbusters](#ghostbusters) or [Rock Band](#rock-band) instead.

- **Tutorial:** https://projects.raspberrypi.org/en/projects/drum-star
- **Level:** Later week
- **Fast feedback:** slow. The first drum sound comes after about 10-15 minutes of setup (backdrop, a name question, the Music extension).
- **Goal:** click drums to earn beats, then spend them to unlock new drums and bigger venues.

### Arrival line
"We're making a drum game. Earn beats to unlock new drums and play bigger venues!"

### Change it
- How many beats does each drum earn? What if the snare costs 5?
- Can you make one drum score more than the others?

### Stretch
- Make the "More beats needed!" message say exactly how many beats you still need.

### Too easy?
- Add a fourth drum and venue that unlock after the conga.

### Watch out
- Uses variables, if/else and broadcasts, plus the **Music** extension.
- Lots of paint-editor chores: copying costumes onto the "Get" buttons, editing the price text.
- Step 2's name question is taken off again and put back in step 6.
- Duplicating "Get snare" copies its "show" script. Students can end up with both show and hide.

---

## Chatbot
**Asking questions, and doing different things depending on the answer.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/chatbot
- **Level:** Beginner
- **Fast feedback:** the chatbot asks your name and says hello back, about 3-5 minutes in.
- **Goal:** make a chatbot that asks questions and reacts to your answers.

### Arrival line
"We're making a character that talks to you, asks you questions, and answers back."

### Change it
- Change what the chatbot says when you answer "yes" or "no".
- What happens if you type "Yes" with a capital letter? Or "yeah"? Can you make it understand more answers?
- Make the chatbot change costume, or the background change, depending on what you say.

### Stretch
- Give your chatbot a personality. Grumpy? Super excited? A pirate?
- Make it a quiz that keeps score.
- Try it in pairs: one of you writes the next bit of code, the other tests it, then swap. Agree what you're going to make it do, and how you'll test it, before you start.

### Too easy?
- [Brain Game](#brain-game), or Clone Wars: https://projects.raspberrypi.org/en/projects/clone-wars

### Watch out
- The code uses the costume names of the "Nano" character. Students who pick a different character need to use their own character's costume names.
- Only an exact "yes" counts as yes ("yeah" goes to the "no" answer). That's a good Change it question.

---

## Brain Game
**Asking questions, doing different things depending on the answer, and a timer.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/brain-game
- **Level:** Later week
- **Fast feedback:** the character asks a times-table question and says if you're right, about 8-12 minutes in.
- **Goal:** a times-tables quiz with random questions and a 30-second countdown.

### Arrival line
"We're making a quiz game. How many can you get right in 30 seconds?"

### Change it
- Change "pick random 2 to 12" to 1 to 5. Easier?
- Change the 30 seconds to 10.
- Use + instead of x for students who don't know their tables yet.

### Stretch
- Add a score that goes up for right answers.

### Too easy?
- Add a start screen and a play button, or make it "first to 10 points".

### Watch out
- **The whole timer script is hidden in a "+" hint** in step 3.
- The question block is a "join" inside a "join": fiddly to build.
- **Mistake in the tutorial:** step 5's code is missing the "forever" loop, so only one question gets asked. Tell students to keep the forever.

---

## Broadcasting Spells
**Making things happen when you click them, and broadcasts: sprites sending each other messages.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/broadcasting-spells
- **Level:** Later week
- **Fast feedback:** the wand follows the mouse after 4 blocks, about 3-5 minutes in. The first spell works about 15 minutes in.
- **Goal:** a magic wand and spell buttons that shrink, grow and turn a fairy into a toad (and back).

### Arrival line
"We're making magic spells. Turn the fairy into a toad!"

### Change it
- Change "change size by -10" to -50, or -1. What happens?
- Change which spell each button sends.

### Stretch
- Add a new spell (disappear, change colour) with its own button.

### Too easy?
- Make a second character that reacts to every spell.

### Watch out
- Step 2 has several paint-editor tasks for the wand. If the wand's costume covers the mouse pointer, **clicks land on the wand and the spell buttons don't work**. Check every student's wand, or give out a ready-made starter.
- Students switch between three sprites a lot.

---

## Make Your Own
**Using everything we've learned to make something of your own.** Best as the last week.

- **Tutorial:** none. Start from a blank project at https://scratch.mit.edu/
- **Level:** Last week
- **Fast feedback:** start with a background and one sprite that does *something* when you click it. Then add more.
- **Goal:** make your own animated (and maybe interactive) project.

### Arrival line
"Last week! Today there's no tutorial. You decide what to make, and you can show your family at the end."

### Pick a theme
Give the class one theme so students aren't staring at a blank screen. Some ideas:
- **Winter celebrations** (if it's December): how do you and your family celebrate? Lights, food, presents, music.
- **A game for your family to play**
- **An animated scene of your favourite place**

### Change it
Same three questions, but now they're all yours. Ask "which bit of code did you write yourself? What does it do?"

### Stretch
- Make your scene interactive: click things to make them change, talk, or play sounds.
- Add music.
- Look at other students' projects. How did they make that work?

### Too easy?
- Make a proper game with a score, a timer and a "game over".
