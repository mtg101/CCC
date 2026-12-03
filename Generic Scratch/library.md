# Scratch Lesson Library
Lessons that fit our [weekly template](teacher_guide.md#each-week). Pick any 6 to make your own course, or use the [example course](example_course.md).

Each lesson has everything a teacher and assistants need on the day: the tutorial link, an arrival line, **Change it** questions, **Stretch** goals and a **Too easy?** option for kids who've done lots of Scratch.

Back to: [Teacher's guide](teacher_guide.md) · [Assistant's guide](assistant_guide.md) · [CONCEPT](CONCEPT.md)

# What makes a good intro lesson
Why the lessons here were picked, and how to judge a new one if you want to pick your own. It all comes from the [2026 learnings](../2026-11/learnings.md).

## Must have
A tutorial goes in the library only if it has all of these:
- **Fast feedback:** something visibly works within the first few steps (about 5 minutes). No 20 minutes of setting up before anything happens.
- **Fits in an hour:** most kids can reach the goal in about 40 minutes, leaving time for late arrivals and show and tell.
- **Standalone:** doesn't need last week's project, an earlier tutorial in a series, or a Scratch account.
- **Room to change it:** there are numbers and blocks kids can change to make it do something different, not just swap the pictures and sounds.
- **More for those who want it:** we can think of Change it questions, Stretch goals and a Too easy? version.
- **Runs on the club laptops:** in the browser, with no installs and no extra kit (webcam, micro:bit, etc.) unless we've planned for it.
- **Still online:** links move. Each lesson says when it was last checked.

## Good signs
- **One new idea**, and it's obvious which one (see [the ideas](#the-ideas-a-course-covers) below).
- **Short, clear steps** a beginner can read, with pictures of the blocks.
- **The starter project opens straight in the browser** from a link, rather than download-then-upload.
- **A theme lots of kids will enjoy** (games, music, animals, space, sport), not just one group.
- **Something to show their family** at the end.

## Warning signs
Why some tutorials don't make it:
- **Lots of setup before anything moves:** drawing backgrounds, centring sprites, copying scripts between sprites, broadcasts that only pay off later. This is the "keep following the instructions, you'll see later..." problem we had with the jumping game in Class 4 and with Nature Rover.
- **Part of a series** that relies on the previous project.
- **Mostly drawing or picking costumes**, with not much code.
- **Needs an account** to save partway through.

## Gotchas: looks simple, isn't
Some projects sound easy ("walk through a forest") but hit a corner of how Scratch works, and turn into lots of fiddly, easy-to-get-wrong steps before the student sees anything. Watch for these when you check a tutorial:
- **Scrolling backgrounds.** The classic. In Scratch, backdrops can't move. So to scroll you have to:
  1. make a backdrop and edit it;
  2. copy it and paste it into a new **sprite**;
  3. make the main sprite **broadcast** "left" and "right" when keys are pressed;
  4. make the background sprite receive those messages and work out how far to move;
  5. do more maths so it **wraps round** when it reaches the edge.

  That's a lot of steps, any of which can go wrong, before anything scrolls.
- **Jumping and gravity.** Getting a sprite to jump and land needs centring sprites, broadcasts and a fair bit of setup first. In Class 4 even the best students only got as far as a basic jump.

A tutorial with a gotcha can still work if the **starter project already has the tricky bit built in**, so kids start from the fun part. You can make one yourself (see [Making your own starter projects](#making-your-own-starter-projects) below). Otherwise, leave it out, or keep it for an advanced class.

Found another one? Add it here.

## Making your own starter projects
A starter project is a Scratch file that's partway through a tutorial. Two ways to use them:
- **A starter project that skips a gotcha.** Start the class from just after the fiddly step (for example, after "scroll the background"), so kids start on the fun part.
- **Catch-up files.** A kid who missed a class or got stuck can open the file for the step they're on and carry on from there, with no account needed.

### By hand
1. Open the tutorial's own starter project in the Scratch editor.
2. Follow the tutorial yourself, up to the end of the step you want to start from.
3. Play it and check it works.
4. **File > Save to your computer.** That gives you a .sb3 file.
5. Repeat for each step you want a file for (just keep going, saving a new file at the end of each step).

Kids open the file with **File > Load from your computer**, no account needed. Put the files somewhere they can download them (a shared drive, a USB stick, or in your course folder here).

### With Claude Code (optional shortcut)
*Only if you use [Claude Code](https://claude.com/claude-code).* This repo has a skill, **scratch-checkpoints** (in [.claude/skills/scratch-checkpoints](../.claude/skills/scratch-checkpoints/README.md)), that does the above for you. Give it a Raspberry Pi Foundation Scratch tutorial and it builds one .sb3 for each step, and tests every file by playing it in the real Scratch engine.
1. Open this repo in Claude Code. The first time, set the skill up: install Python and Node (see [Installing Python and Node](#installing-python-and-node) below), then run `npm install` and `npx playwright-core install chromium` in the skill's folder (or ask Claude to).
2. Ask Claude something like: *"Make checkpoint files for https://projects.raspberrypi.org/en/projects/nature-rover"*.
3. Claude tells you where the files are, and anything in the tutorial that doesn't match its starter project.

**Example: [Nature Rover](https://projects.raspberrypi.org/en/projects/nature-rover).** A classic scrolling background and broadcasts tutorial: kids set up broadcasts for the arrow keys and do the scrolling maths before they get to the fun part, collecting samples. The skill builds a file for every step, so you can start the class from the file just after the scrolling steps, with the rover already driving and the scenery already scrolling.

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

**Check it worked:** close and reopen your terminal (or VS Code), then type:
```
python --version
node --version
```
(on a Mac, use `python3 --version`). You should see something like `Python 3.13.1` and `v22.11.0`. Any Python 3 is fine; Node needs to start with v18 or higher.

**Stuck?** Ask Claude Code: *"Check whether Python and Node are installed, and help me install them if not."*

**Either way, play each file in the real Scratch editor for a couple of minutes** before giving it to kids.

## The ideas a course covers
Each lesson in a course should bring one new idea, building up over the 6 weeks. We want **at least 2 lessons for each idea** in the library, so teachers have a real choice.

| Idea | Scratch blocks | Lessons in the library |
|---|---|---|
| Click something and it happens | Events ("when this sprite clicked"), sounds, looks | [Drum Star](#drum-star) |
| Things move on their own, and keep going | Motion, "forever" and "repeat" loops | [Lost in Space](#lost-in-space) |
| Follow the mouse, notice what you bump into | "point towards", "touching" | [Boat Race](#boat-race) |
| Keyboard controls, scores and game rules | "when key pressed", variables | [Beat the Goalie](#beat-the-goalie) |
| Ask a question, do different things depending on the answer | "ask and wait", "if... else" | [Chatbot](#chatbot) |
| Your own project | Anything so far | [Make Your Own](#make-your-own) |

**Later ideas**, for Too easy? options or an advanced class: clones (lots of copies of a sprite), broadcasts (sprites sending each other messages), the pen (drawing), lists, and making your own blocks.

## Checking a candidate
When you try a tutorial, write down:
- **Minutes until something works** (time yourself from a blank screen).
- **The one new idea** it brings, from the table above.
- **Any warning signs or gotchas.**
- **One Change it, one Stretch and one Too easy?** idea. If you can't think of these, it probably isn't a good lesson for us.

If it passes, write it up in [the lessons](#the-lessons) below and add it to the ideas table.

# The lessons

| Lesson | Teaches | Level | Last checked |
|---|---|---|---|
| [Drum Star](#drum-star) | Clicking things to make them happen, a score | First week | Not yet |
| [Lost in Space](#lost-in-space) | Making sprites move on their own, loops | Beginner | Not yet |
| [Boat Race](#boat-race) | Following the mouse, checking what you've hit | Beginner | Not yet |
| [Beat the Goalie](#beat-the-goalie) | Keyboard controls, scores, game rules | Beginner | Not yet |
| [Chatbot](#chatbot) | Asking questions, doing different things depending on the answer | Beginner | Not yet |
| [Make Your Own](#make-your-own) | Using everything so far on your own idea | Last week | n/a |

The **Level** is a rough guide. "First week" means it's gentle enough for kids who have never used Scratch.

# Candidates to check
Tutorials that might make good lessons. Try each one against the checklist above, then write it up below (or cross it off, saying why).

- [ ] Clone Wars: https://projects.raspberrypi.org/en/projects/clone-wars (currently the "Too easy?" for Chatbot; might be a lesson in its own right for a more advanced class)
- [ ] Browse the Raspberry Pi Scratch projects: https://projects.raspberrypi.org/en/technology/scratch
- [ ] Scratch's own tutorials: https://scratch.mit.edu/ideas
- [ ] Other sources (to find)

To add a lesson: copy an entry below, fill in every heading, add it to the table, and set **Last checked** to the month you clicked through it.

---

## Drum Star
**Making things happen when you click them.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/drum-star
- **Level:** First week
- **Fast feedback:** click a drum, hear a sound, in the first couple of steps.
- **Goal:** make the drum kit work, with a score.

### Arrival line
"We're making a drum kit you can play by clicking, and it'll keep score!"

### Change it
- Change the number in the "change score by" block. What happens? Can you make one drum score more than the others?
- Can you make the drum grow, or change colour, when you click it?
- What if pressing a key on the keyboard played the drum too?

### Stretch
- Add another instrument you can buy. What sound does it make? How much does it cost?
- Show your rockstar when you click their name.
- Animate the background: do the balloons move? Can you pop them? Does it need a disco ball?

### Too easy?
- Make a 4-key piano from a blank project, without a tutorial.

---

## Lost in Space
**Making sprites move on their own.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/lost-in-space
- **Level:** Beginner
- **Fast feedback:** the rocket moves across the screen in the first step.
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
- Steer the rocket with the arrow keys or the mouse. What happens if it hits something?

### Too easy?
- Make an asteroid field where the asteroids bounce off the edges and off each other.

---

## Boat Race
**Following the mouse, and checking what you've bumped into.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/boat-race
- **Level:** Beginner
- **Fast feedback:** the boat follows the mouse in the first few blocks.
- **Goal:** race the boat to the finish without hitting the walls.

### Arrival line
"Today's a racing game. Steer your boat with the mouse and don't crash!"

### Change it
- Make the boat faster or slower. Which number do you change?
- What happens when you hit a wall? Can you change it to something else (go back to the start, lose a life, make a noise)?
- Change the colour of the walls in the background. Does the game still work? Why not?

### Stretch
- Add things that speed you up, or slow you down.
- Add a timer, and try to beat your best time.
- Design a harder course, or a second level.

### Too easy?
- Make it a two-player race: one boat with the mouse, one with the keyboard.

---

## Beat the Goalie
**Keyboard controls, scores, and games with rules.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/beat-the-goalie
- **Level:** Beginner
- **Fast feedback:** the football moves in the very first step.
- **Goal:** score goals, and keep the score.

### Arrival line
"We're making a football game. You shoot, the computer's in goal. Can you beat it?"

### Change it
- Make the goalie faster or slower. What happens to the game?
- Change which keys do what.
- Can you make a miss take a point off?

### Stretch
- Add a time limit, or "first to 5 wins".
- Change the sport! Basketball? Hockey? Throwing snowballs?
- Make the goalie move in a less predictable way.

### Too easy?
- Make it two-player: one person shoots, the other person controls the goalie.

---

## Chatbot
**Asking questions, and doing different things depending on the answer.**

- **Tutorial:** https://projects.raspberrypi.org/en/projects/chatbot (check this one first: it may have moved)
- **Level:** Beginner
- **Fast feedback:** the chatbot asks your name and says hello back in the first steps.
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
- Clone Wars: https://projects.raspberrypi.org/en/projects/clone-wars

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
Give the class one theme so kids aren't staring at a blank screen. Some ideas:
- **Winter celebrations** (if it's December): how do you and your family celebrate? Lights, food, presents, music.
- **A game for your family to play**
- **An animated scene of your favourite place**

### Change it
Same three questions, but now they're all yours. Ask "which bit of code did you write yourself? What does it do?"

### Stretch
- Make your scene interactive: click things to make them change, talk, or play sounds.
- Add music.
- Look at other kids' projects. How did they make that work?

### Too easy?
- Make a proper game with a score, a timer and a "game over".
