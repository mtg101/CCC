# scratch-checkpoints

A Claude Code skill that builds catch-up checkpoint files for Raspberry Pi Foundation Scratch courses: one `.sb3` per course step, so a pupil who missed a session or got stuck can open the project as it should be at that step. Each file is tested by playing it in the real Scratch engine before you get it.

## Install

1. Put this folder in your Claude Code skills folder:
   - for you only: `~/.claude/skills/scratch-checkpoints/`
   - or for one project: `<project>/.claude/skills/scratch-checkpoints/`
2. If any files end in `.js.txt`, rename them to `.js` (or ask Claude to). Then, in that folder, run once:
   ```
   npm install
   npx playwright-core install chromium
   ```
   You need Python 3 and Node 18 or later.

## Use

In Claude Code, ask for example:

> Make checkpoint files for https://projects.raspberrypi.org/en/projects/nature-rover

It downloads the course, builds one file per step, tests each one, and tells you where they are and where the course text and starter project disagree. Open each file in the Scratch editor and play it for a minute before giving it to pupils.

## Your own preferences

Create a `LOCAL.md` file next to `SKILL.md` to change the defaults, for example:

```
- Copy finished files to ~/Desktop/coding-club/.
- Name files "<Course> step N.sb3".
```

## Layout

- `SKILL.md`: the instructions Claude follows
- `REFERENCE.md`: the build DSL and test harness
- `lib/`: the tools
- `examples/`: build and test scripts for two courses, used as templates

Course work is not stored here: each course gets a `<slug>/` folder (course material, build and test scripts, finished files, screenshots) in whatever folder you run Claude Code from.
