# scratch-checkpoints

A Claude Code skill that builds catch-up checkpoint files for Raspberry Pi Foundation Scratch courses: one `.sb3` per course step, so a student who missed a session or got stuck can open the project as it should be at that step. Each file is tested by playing it in the real Scratch engine before you get it.

The original skill was made by Tom and his Claude. Thanks, Tom! It's been adapted and tested here for Catford Coding Club.

**Licence:** Tom keeps the copyright. He hasn't given it a licence, but has told us informally that we can use it for our classes and that he's happy for others to use it too. So it's shared here with his permission, not under this repo's GPL (our changes included), until he picks a licence. See [Licence](../../../LICENSING.md) for what that means.

## Install

1. Put this folder in your Claude Code skills folder:
   - for you only: `~/.claude/skills/scratch-checkpoints/`
   - or for one project: `<project>/.claude/skills/scratch-checkpoints/`

   Browsing this on GitHub? GitHub can't download one folder, so either ask Claude Code to *"install the Claude Code skill at https://github.com/mtg101/CCC/tree/main/.claude/skills/scratch-checkpoints into my personal skills folder"*, or download the whole repo (green **Code** button, **Download ZIP**) and copy this folder out of it. Step by step: [Getting the skill](../../../Intro%20Scratch%20Course/starter_projects.md#getting-the-skill).
2. If any files end in `.js.txt`, rename them to `.js` (or ask Claude to). Then, in that folder, run once:
   ```
   npm install
   npx playwright-core install chromium
   ```
   You need Python 3 and Node 18 or later.

## Use

In Claude Code, ask for example:

> Make checkpoint files for https://projects.raspberrypi.org/en/projects/nature-rover

It downloads the course, builds one file per step, tests each one, and tells you where they are and where the course text and starter project disagree. Open each file in the Scratch editor and play it for a minute before giving it to students.

## Check it works
After setting it up, or if fetching a course fails, run:
```
python3 tests/test_fetch.py
```
It downloads two real courses (Nature Rover, and the one-screen Boat Race) and checks the steps and starter projects arrive. It ends with `OK` or a list of what's missing. It only needs Python and an internet connection.

To check the whole skill, run:
```
python3 tests/test_build.py
```
It downloads Nature Rover and Puzzle Room, builds a checkpoint file for every step (using the finished examples in `examples/`), and plays every file in the real Scratch engine in a hidden browser: about 160 checks. Then it breaks one file on purpose to make sure the checks catch it. It takes a few minutes, needs the setup above, and makes `gallery.html`, a page with a screenshot of every checkpoint, so you can see them without opening Scratch.

In the CCC repo both tests also run on GitHub (see [.github/workflows/scratch-checkpoints.yml](../../../.github/workflows/scratch-checkpoints.yml)):
- **once a week**, on Monday mornings, so we notice if Raspberry Pi changes where their courses live;
- **whenever a push changes this skill**, so we notice if we broke it.

How it runs on GitHub, seeing the results, and what to do if it fails: [TESTS.md](../../../TESTS.md).

## Changes

- **January 2027: `glob` raised again.** Dependabot flagged four more problems in `glob` (its ignore patterns could be bypassed), in the version our own `overrides` line was holding it at, so its automatic fix couldn't move it. The override is now `^15.0.14` (15.0.21 installed). Both tests pass with it. Only `hull.js` is still open, as below.
- **December 2026: a build test.** `tests/test_build.py` builds and plays the two examples end to end. The examples' `build.py` files now take a course folder (`python3 build.py <COURSE_DIR>`) and find the `ref/` folders under their new names.
- **December 2026: security updates.** GitHub's Dependabot flagged 16 known problems in the Node packages the tests use. Fixed: `undici` and `dompurify` updated, and `package.json` now has `overrides` forcing newer `uuid` and `glob` (Scratch's own packages ask for old ones). Checked by building and playing real Scratch projects through `lib/check.js`, and by `tests/test_fetch.py`.
  - **Still open: `hull.js` (critical, "code injection").** Scratch's drawing engine (`scratch-render`) uses it, and every version of `hull.js` is affected, so there's nothing to update to. It's not a real risk here: the bug is in `hull.js`'s optional `format` setting, which it turns into code, and Scratch never uses it (it calls `hull(points, Infinity)` with sprite outline points only). The tests also run Scratch's ready-built files, which have their own copy baked in. When Scratch releases a version without it, update and this alert goes away.
- **December 2026: tutorials now come from GitHub.** Raspberry Pi's old content API (`learning-admin.raspberrypi.org/api/v1`), which `lib/fetch_course.py` used, started returning "not found" for every course, so fetching failed. The script now reads each course's public GitHub repository instead. Raspberry Pi keeps every course's source on GitHub, at [github.com/raspberrypilearning](https://github.com/raspberrypilearning), one repository per course, named after the course's slug. For example, [Nature Rover](https://projects.raspberrypi.org/en/projects/nature-rover) is [github.com/raspberrypilearning/nature-rover](https://github.com/raspberrypilearning/nature-rover). So:
  - The steps (`ref/stepN.txt`) are the course's Markdown, not text taken from the web page. They're numbered as on the website, and the Scratch blocks are still in scratchblocks text.
  - It also downloads every .sb3 in the repository to `ref/repo/`. The newer one-screen courses (names starting `editor-`) keep their starter and complete projects there, so these work too.
  - It needs no login. Listing a repository's files uses GitHub's API, which allows 60 requests an hour without one: plenty for a few courses. If that limit is hit, it still fetches the steps but skips the .sb3 files.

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
- `tests/`: the download test (courses still download) and the build test (the two worked examples build and play)

Course work is not stored here: each course gets a `<slug>/` folder (course material, build and test scripts, finished files, screenshots) in whatever folder you run Claude Code from.
