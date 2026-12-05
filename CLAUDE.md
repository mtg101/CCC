# CLAUDE.md

## What this is
CCC is **Catford Coding Club**: a volunteer/charity coding club for school-age kids in London, UK.

- Each course is **6 weeks** of **1-hour sessions on Saturday mornings**.
- This repo is Russell's planning ground, and it's also shared with helpers and students so they can find links, guides and handouts. Write with both audiences in mind.
- Everything is Markdown, read on GitHub.

## Folder layout
- `README.md`: top-level index of courses and ideas, with links. Update it when a course or idea is added.
- `PLAN.md`: planning status and open to-dos for every course. Update it when a course moves on.
- `TESTS.md`: the automatic checks GitHub runs (GitHub Actions, in `.github/workflows/`): what they check, when they run, and what to do if one fails. Update it when a test is added or changed.
- `Scratch 2026-11/`: the first Scratch course (November 2026). `README.md` (start here), class handouts and links, `lessons.md`, and **`learnings.md`**: what worked and what didn't. New courses should follow its lessons (mixed abilities in every class, fast visible feedback, more for those who find it too easy).
- `Intro Scratch Course/`: the reusable intro-to-Scratch course built from those learnings. Different teachers run it and pick their own lessons: `teacher_guide.md`, `assistant_guide.md`, `library.md` (lessons to choose from; the full details of each lesson live here only), `choosing_lessons.md` (what makes a good intro lesson, gotchas, checking a new tutorial), `starter_projects.md` (sharing starter and catch-up projects, by hand or with the skill), `example_course.md` (a ready-made 6 weeks linking to the library), `handout.md` (students, for the example course), and `README.md` (start here: what the course is and why it works this way).
- `Microbit/`: BBC micro:bit courses. `README.md` introduces both (with `under_construction.svg` while they're drafts). One numbered folder per course:
  - `1 - Microbit and Makecode Blocks/`: MakeCode Blocks intro (README, student page, kit list, draft BOM shopping list, traffic lights, festive lights project).
  - `2 - Microbit Blocks to Python/`: follow-on using MakeCode's Blocks/Python flip, ending in MicroPython.
- `.claude/skills/scratch-checkpoints/`: Claude Code skill that builds tested per-step .sb3 checkpoint files for Raspberry Pi Foundation Scratch tutorials (starter projects that skip a gotcha, catch-up files). Shared here so other teachers can use it; documented for them in `Intro Scratch Course/starter_projects.md`. `node_modules` is not committed: run `npm install` and `npx playwright-core install chromium` in the folder first. Its `tests/test_fetch.py` checks courses still download, and `tests/test_build.py` builds and plays the two worked examples end to end. Both run on GitHub once a week and on any push that changes the skill (see `TESTS.md`).
- `Other Courses/`: ideas, not yet courses.
  - `IDEAS.md`: ideas for future courses, split into Russell's own ideas and other suggestions.
  - `Science Ninja Team Gatchaman/`, `Butlerian Jihad/`: concept notes for group-project and offline/mesh-network sessions. They move up to the top level if they become real courses.

## Conventions
- **Safeguarding: only the Club Manager contacts families.** Teachers and helpers never email families themselves: guides should say "ask the Club Manager to send...".
- **No show and tell to the class** when everyone has made the same project (it leaves students who are behind feeling bad, and the projects look alike). Instead, encourage students to show their family what they made at pickup.
- **Say "students", not "kids"**, in course material.
- Folders named with a date (like `Scratch 2026-11`) are courses that actually ran.
- Russell pre-creates folders with the course names he wants, sometimes empty (so they won't show up on GitHub until they hold a file). Put new course material **inside** his existing folder rather than making a new one.

## How Russell works
- Make changes as **local edits** in this folder. Russell reviews them in VS Code.
- **Commit and push only when he asks.** Don't open pull requests unless he asks.

## Git rules
- **Git: only ever add to the history, never change what's there.** Every past commit stays exactly as it is, so the user can always go back.
  - **Allowed:** looking (`git status`, `log`, `diff`, `show`, `fetch`); `git add` and `git commit` (a new commit on top, only the files of this change); `git push origin main`, plain; `git pull --ff-only` (only takes GitHub's new commits when nothing here clashes).
  - **Never:** `--force` or `-f` on anything (push included, and `--force-with-lease`); `commit --amend`; `rebase`; `reset` of any kind; `revert`, `cherry-pick` or `merge` unless the user asks for that one; deleting or moving a branch or tag (here or on GitHub); `checkout`, `restore`, `clean` or `stash` that throw away changes not yet committed; rewriting history (`filter-branch`, `filter-repo`); `gc`/`prune`; changing git's settings or the remote.
  - **When git says no** (a push refused because GitHub has commits this PC doesn't, a pull that isn't a fast-forward, a clash): stop, say what it said, and ask. Never try something stronger to get round it.
