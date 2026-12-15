# Intro Scratch Course: Starter Projects
A starter project is a Scratch project that's partway through a tutorial. Two ways to use them:
- **A starter project that skips a gotcha.** Start the class from just after the fiddly step (for example, after "scroll the background"), so students start on the fun part.
- **Catch-up projects.** A student who missed a class or got stuck can open the project for the step they're on and carry on from there.

Back to: [Lesson library](library.md) · [Teacher's guide](teacher_guide.md) · [Choosing lessons](choosing_lessons.md)

You'll need a Scratch account to share projects (Scratch asks you to confirm your email address before you can share).

## Sharing with students
Share each starter project on Scratch and give students the link (on the big screen, or in your course's handout). When they open it:
- **See inside** opens it in the editor. This works **without an account**, so every student can use it.
- **Remix** saves their own copy to their account, if they have one and are logged in.

Shared projects are public on Scratch, so give them a clear title (like "Boat Race: start from step 4") and nothing personal.

## By hand
1. Log in to Scratch and open the tutorial's starter project.
2. Follow the tutorial yourself, up to the end of the step you want to start from.
3. Play it and check it works.
4. Give it a clear title, click **Share**, and copy the link.
5. Want one for another step? **File > Save as a copy**, carry on to the end of the next step, and share that one too.

## With Claude Code (optional shortcut)
*Only if you use [Claude Code](https://claude.com/claude-code).* This repo has a skill, **scratch-checkpoints** (in [.claude/skills/scratch-checkpoints](../.claude/skills/scratch-checkpoints/README.md)), that does the above for you. Give it a Raspberry Pi Foundation Scratch tutorial and it builds one Scratch file (a **.sb3**) for each step, and tests every file by playing it in the real Scratch engine. (The original skill was made by Tom and his Claude: thanks, Tom! Tom keeps the copyright: it's shared here with his permission, which includes other teachers using it, but it has no licence yet: see [Licence](../README.md#licence-open-source-and-copyleft).)
1. **Get the skill** onto your computer (once: see [Getting the skill](#getting-the-skill) below).
2. **Set it up** (once): install Python and Node (see [Installing Python and Node](#installing-python-and-node) below), then ask Claude Code to *"set up the scratch-checkpoints skill"*.
3. Ask Claude something like: *"Make checkpoint files for https://projects.raspberrypi.org/en/projects/nature-rover"*.
4. Claude tells you where the files are, and anything in the tutorial that doesn't match its starter project.
5. Put the files you want on Scratch and share them (below).

### Putting Claude's .sb3 files on Scratch
A .sb3 file is a whole Scratch project saved as one file on your computer. For each one:
1. Log in to Scratch and click **Create** to open the editor.
2. **File > Load from your computer**, and pick the .sb3 file.
3. Play it for a couple of minutes to check it works.
4. Give it a clear title, click **Share**, and copy the link for students (see [Sharing with students](#sharing-with-students)).

**Example: [Nature Rover](https://projects.raspberrypi.org/en/projects/nature-rover).** A classic scrolling background and broadcasts tutorial: students set up broadcasts for the arrow keys and do the scrolling maths before they get to the fun part, collecting samples. The skill builds a file for every step, so you can start the class from the project just after the scrolling steps, with the rover already driving and the scenery already scrolling.

It only works for Raspberry Pi Foundation tutorials (projects.raspberrypi.org).

### Getting the skill
A skill is just a folder of files. Claude Code looks for skills in your **personal skills folder**, and once the skill is there it works whichever folder you open Claude Code in:
- **Windows:** `C:\Users\<your name>\.claude\skills\`
- **Mac and Linux:** `~/.claude/skills/` (the `.claude` folder in your home folder)

Claude Code makes the `.claude` folder the first time you run it. You may need to make `skills` inside it.

You don't need to know git. Pick one:

**Easiest: ask Claude Code.** Open Claude Code in any folder and ask:

> Install the Claude Code skill at https://github.com/mtg101/CCC/tree/main/.claude/skills/scratch-checkpoints into my personal skills folder, then set it up.

**By hand, from the GitHub website.** GitHub can't download a single folder, so download the whole repo as a ZIP and copy the skill out of it:
1. On the repo's main page (https://github.com/mtg101/CCC), click the green **Code** button, then **Download ZIP**.
2. Unzip it, and find the `scratch-checkpoints` folder inside `.claude`, then `skills`. On a Mac, folders starting with a dot are hidden: press **Cmd+Shift+.** in Finder to show them.
3. Copy the `scratch-checkpoints` folder into your personal skills folder.

**Already have the repo on your computer** (with git or GitHub Desktop)? Nothing to copy: open the repo folder in Claude Code and it finds the skill there.

Then **restart Claude Code**, because it looks for skills when it starts. To check, ask it: *"Do you have the scratch-checkpoints skill?"*

Your copy doesn't update itself. If the skill changes here (see the Changes list in its [README](../.claude/skills/scratch-checkpoints/README.md)), get it again the same way.

### Installing Python and Node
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
