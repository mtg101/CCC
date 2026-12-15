---
name: scratch-checkpoints
description: Build catch-up checkpoint .sb3 files for a Raspberry Pi Foundation Scratch course (projects.raspberrypi.org): one cumulative project per course step, built from the official starter by editing project.json, then tested by playing each one in a real Scratch VM and renderer in headless Chromium. Can also build an extended "complete" version on request. Use when someone wants checkpoint, catch-up or per-step Scratch projects for a class or club, or wants to test or validate .sb3 files.
---

# scratch-checkpoints

This skill folder (the directory this SKILL.md is in, written `$SKILL` below) holds the toolkit only. Course work goes in the user's current working directory, never in this folder: run every command below from the working directory, with `SKILL=<this folder>` set first.

- `$SKILL/lib/`: shared tools (fetch a course, build DSL, browser test harness, checker)
- `$SKILL/examples/nature-rover/` and `$SKILL/examples/puzzle-room/`: a finished `build.py` and `tests.js` for two courses. For a new course, copy whichever is closer into `<slug>/` and adapt it, pointing the `lib` import at `$SKILL/lib` (see step 4). Each runs as `python3 build.py <COURSE_DIR>` against the `ref/` that `fetch_course.py` creates. `tests/test_build.py` builds and plays both, so if it passes the toolkit works end to end.
- `<slug>/` in the working directory: created per course, holding `build.py`, `tests.js`, `ref/` (downloaded course material), `out/` (built .sb3), `screenshots/`
- DSL and harness details: [REFERENCE.md](REFERENCE.md)

If a `LOCAL.md` file exists in this folder, read it first. It holds the user's own preferences (where to deliver files, what to report, extra steps) and overrides the defaults below.

## Setup (first run only)

If any files end in `.js.txt` (email filters block `.js` attachments), rename them to `.js` first: `find . -name '*.js.txt' -exec sh -c 'mv "$1" "${1%.txt}"' _ {} \;`

Run these inside `$SKILL` (the only commands that run there):
```
npm install
npx playwright-core install chromium
```

Needs Python 3 (standard library only) and Node 18+. If either install fails, stop and tell the user; don't work around it.

## Workflow

1. **Fetch the course.** The course site is a JavaScript app, so ordinary web fetching returns nothing useful. The script reads the course's public GitHub repository instead (`github.com/raspberrypilearning/<slug>`).
   ```
   python3 $SKILL/lib/fetch_course.py <slug> <slug>
   ```
   The slug is the last part of the course URL, e.g. `projects.raspberrypi.org/en/projects/nature-rover` → `nature-rover`. Read every `ref/stepN.txt` in full. Steps are numbered as on the website. They are the course's Markdown: Scratch blocks are in ```` ```blocks3 ```` sections, in scratchblocks text, and `+` marks lines added at that step. `--- task ---` marks what students do; detail is often hidden in `--- collapse ---` and `--- hints ---` sections, so read those too.
2. **Pick the base.** Compare `ref/starter`, `ref/repo/*` (every .sb3 in the course's repository: one-screen `editor-` courses keep their starter and complete projects only here), `ref/offline` and any file the user supplies with `lib/summ.py` and `lib/dump.py`. Use the official online starter unless told otherwise. A user's own file may be a worked copy with code already in it, and offline starters can be an older version of the course. Say which you used and why.
3. **Find where the course and starter disagree** before building. Seen so far:
   - sprites the text says exist but the starter lacks (Puzzle Room arrows)
   - colours in `touching color` that don't match the costume (Nature Rover #FFA500 vs the real #ff951c)
   - two different values for the same thing in the text
   Fix with the course's own assets: copy sprites from the linked complete project (`copy_sprite`). Never draw your own.
4. **Write `<slug>/build.py`**: import the DSL with `sys.path.insert(0, os.environ.get('SCRATCH_CHECKPOINTS_LIB', os.path.expanduser('~/.claude/skills/scratch-checkpoints/lib')))`, adjusting the default if `$SKILL` lives elsewhere. One function per course step that adds exactly that step's scripts, variables, broadcasts and sprites, applied cumulatively. Use `replace_script` where the course changes an existing script. Follow the course's final version of each script, including its block order and values. Use the names students will see (`'Monet'`, `'button pressed'`). Output: `<slug>/out/<Course> - N <short label>.sb3`.
5. **Write `<slug>/tests.js`**: for each step, play it the way a student would: arrow keys, real clicks on sprites (`S.clickSprite`), mouse movement, touching and colour checks. Assert positions, variables, costumes and speech. Tests are cumulative: step N also runs all earlier tests.
6. **Run the checks** until everything passes, then confirm that a deliberately broken file fails:
   ```
   python3 <slug>/build.py
   node $SKILL/lib/check.js <slug>/tests.js <slug>/out/*.sb3
   ```
   `check.js` checks the zip and JSON, that every md5ext asset is present, parent/next/input links, that costume/sound/broadcast/procedure names exist, the scratch-parser schema, that the file loads in the VM and renderer, and the course tests. It saves one screenshot per file to `<slug>/screenshots/`. Look at the screenshots.
7. **Deliver.** By default, leave the files in `<slug>/out/` under the working directory and tell the user the full path. Never overwrite a file the user gave you.

## Report to the user

- The file list, and the line "all checks pass". Say plainly whether you are done or are waiting on them.
- **What I couldn't match exactly**: each course/starter mismatch and the default you chose.
- **Odd behaviour in the course's own code** that the tests found (for example, the hollow-ring crosshair only registers a hit with its edge). Students will ask about it.
- **Editor check**: suggest a 2-minute play-through of each file in the real Scratch editor. The editor shows variable monitors, which the test renderer doesn't.

## Extended "complete" project (only when asked)

Build it on the last checkpoint as an extra step, using the course's own upgrade ideas and assets. Don't copy the Raspberry Pi Foundation's demo project: it can use old message names. Use every relevant costume, keep the course's patterns (My Blocks, broadcasts, `if touching`), and add tests for each new mechanic.

## Gotchas

- Without a renderer, `setSize` does nothing and touching is always false. That is why the tests run in a browser.
- `set variable` stores text ("100"), so compare with `Number()`.
- Broadcast and variable names must exist on the Stage (`add_broadcast`, `add_var`).
- If two sample sprites overlap, one click triggers both. Keep them apart in tests.
- If Chromium fails to launch, rerun `npx playwright-core install chromium`. On Linux it may also need `npx playwright-core install-deps chromium`.
