# CLAUDE.md

## What this is
CCC is **Catford Coding Club**: a volunteer/charity coding club for school-age kids in London, UK.

- Each course is **6 weeks** of **1-hour sessions on Saturday mornings**.
- This repo is Russell's planning ground, and it's also shared with helpers and students so they can find links, guides and handouts. Write with both audiences in mind.
- Everything is Markdown, read on GitHub.

## Folder layout
- `README.md`: top-level index of courses and ideas, with links. Update it when a course or idea is added.
- `PLAN.md`: planning status and open to-dos for every course. Update it when a course moves on.
- `SHORT_LINKS.md`: short links for class pages (mtg101.github.io/CCC/<name>), one table row each. `.github/workflows/short-links.yml` runs `.github/scripts/build_short_links.py` to publish them on GitHub Pages as pages that jump to the file on GitHub, plus a `/tv` page for the classroom TV: the row's course, title and summary (what we're doing this week) and the short link in giant letters. Put a page's short link (and its TV version) at its top.
- `TESTS.md`: the automatic checks GitHub runs (GitHub Actions, in `.github/workflows/`): what they check, when they run, and what to do if one fails. Update it when a test is added or changed.
- `Scratch 2026-11/`: the first Scratch course (November 2026). `README.md` (start here), class handouts and links, `lessons.md`, and **`learnings.md`**: what worked and what didn't. New courses should follow its lessons (mixed abilities in every class, fast visible feedback, more for those who find it too easy).
- `Intro Scratch Course/`: the reusable intro-to-Scratch course built from those learnings. Different teachers run it and pick their own lessons: `teacher_guide.md`, `assistant_guide.md`, `library.md` (lessons to choose from; the full details of each lesson live here only), `choosing_lessons.md` (what makes a good intro lesson, gotchas, checking a new tutorial), `starter_projects.md` (sharing starter and catch-up projects, by hand or with the skill), `example_course.md` (a ready-made 6 weeks linking to the library), `handout.md` (students, for the example course), and `README.md` (start here: what the course is and why it works this way).
- `Microbit/`: BBC micro:bit courses. `README.md` introduces both. A course still being drafted shows `under_construction.svg` at the top of its README (now Blocks to Python and micro:bit Inventors). One numbered folder per course, plus `tools/draw_wiring.py`, which draws every course's wiring diagrams into that course's `diagrams/` (change the circuit in the script and rerun it; never edit the SVG or PNG by hand):
  - `1 - Microbit and Makecode Blocks/`: MakeCode Blocks intro (README, student page `students.md` (the course and links to each week), one handout per week `week_1.md` to `week_6.md` (Week 6 splits into `week_6_kit.md` and `week_6_nokit.md`), kit list, draft BOM shopping list, festive lights project, which is Week 6's light strips on crocodile clips). No breadboards: those are micro:bit Inventors'. Its `diagrams/` holds the light strip diagrams.
  - `2 - Microbit Blocks to Python/`: follow-on using MakeCode's Blocks/Python flip, ending in MicroPython. **Never uses kit**: just micro:bits, so no kit/no-kit split. README, helpers' session plans `sessions.md`, student course page `students.md`, one handout per week `week_1.md` to `week_6.md`, and `cheatsheet.md`. Breadboard and screen material goes in micro:bit Inventors (Blocks) or the later Python Inventors idea, never here.
  - `3 - Microbit Inventors/`: the other way on from the Blocks course: real circuits on a breadboard (Kitronik 5609), coded in Blocks. **Only runs if we buy all its kit**, so no no-kit versions. README (for helpers), student page `students.md`, one handout per week `week_1.md` to `week_6.md`, `KIT.md`, draft `BOM.md` (the breadboard kit), and `diagrams/`. One kit box per pair.
- `.claude/skills/scratch-checkpoints/`: Claude Code skill that builds tested per-step .sb3 checkpoint files for Raspberry Pi Foundation Scratch tutorials (starter projects that skip a gotcha, catch-up files). Shared here so other teachers can use it; documented for them in `Intro Scratch Course/starter_projects.md`. `node_modules` is not committed: run `npm install` and `npx playwright-core install chromium` in the folder first. Its `tests/test_fetch.py` checks courses still download, and `tests/test_build.py` builds and plays the two worked examples end to end. Both run on GitHub once a week and on any push that changes the skill (see `TESTS.md`).
- `Other Courses/`: ideas, not yet courses.
  - `IDEAS.md`: ideas for future courses, split into Russell's own ideas and other suggestions.
  - `Python Inventors/`: `oled_sessions_notes.md`, the dropped OLED kit track of Blocks to Python, kept as notes for that later course.
  - `Science Ninja Team Gatchaman/`, `Butlerian Jihad/`: concept notes for group-project and offline/mesh-network sessions. `Butlerian Jihad/classes.md` has two drop-in classes for when the internet's down. They move up to the top level if they become real courses.

## Conventions
- **Safeguarding: only the Club Manager contacts families.** Teachers and helpers never email families themselves: guides should say "ask the Club Manager to send...".
- **No show and tell to the class** when everyone has made the same project (it leaves students who are behind feeling bad, and the projects look alike). Instead, encourage students to show their family what they made at pickup.
- **Say "students", not "kids"**, in course material.
- **Write "micro:bit"** (with the colon, all lower case, even at the start of a sentence or heading), matching the brand, and **"MakeCode"**. Not "Microbit" or "Micro:bit". Folder names and web addresses keep their spelling, so links don't break. Courses that already ran (dated folders) stay as they were.
- **Every real course has short links:** each week's student handout gets a row in `SHORT_LINKS.md` (short name, page, and for the TV page the course name, the week's title and a one-line summary), and at its top: `**Short link to this page: [mtg101.github.io/CCC/<name>](https://mtg101.github.io/CCC/<name>)** ([TV version](https://mtg101.github.io/CCC/<name>/tv))`. Name them by course and week (`nov26-3`, `mb1-3`). A course with a single handout for the whole course (like the Intro Scratch Course) gets one short link and TV page for the course instead (`scratch`), with the course's title and summary. Courses in `Other Courses/` are still ideas and don't need them; add them when a course is promoted to a real one.
- **Breadboard lessons (any course):** every circuit gets an SVG wiring diagram (plus its PNG), drawn by `Microbit/tools/draw_wiring.py` (reuse an existing diagram when the circuit is the same), and every breadboard lesson has a **no-kit version** for when the kit is missing or short. **Exception:** a course that only runs when we have all its kit (micro:bit Inventors) has no no-kit versions.
- **No "press as fast as you can" games** (reaction timers, who-presses-first buzzers): excited students bash the buttons and break them, on the micro:bit or the breadboard.
- **Breadboard courses wire up something new:** don't add a part the micro:bit already has (a light or temperature sensor, a speaker). Distance sensors, knobs, screens and so on.
- **No soldering, ever.** Russell can't solder, and students never use hot soldering irons. Every part must push in, clip on or plug in. Header pins must come already fitted, or be hammer headers (tapped in, no solder).
- **Lessons that may or may not have their kit** (breadboards, OLED screens and so on): never put both versions on one handout. The week gets a general handout that only points to two separate handouts, with the kit and without (like micro:bit 1's `week_6.md`, `week_6_kit.md` and `week_6_nokit.md`). All three get their own short link and TV page (`mb1-6`, `mb1-6-kit`, `mb1-6-nokit`).
- Folders named with a date (like `Scratch 2026-11`) are courses that actually ran.
- **New course folders:** create one once Russell has agreed the course and its name. If he's already made a folder for it (sometimes empty, so it won't show up on GitHub until it holds a file), put the material inside that rather than making another.

## How Russell works
- Make changes as **local edits** in this folder. Russell reviews them in VS Code.
- **Commit and push only when he asks.** Don't open pull requests unless he asks.

## Git rules
- **Git: only ever add to the history, never change what's there.** Every past commit stays exactly as it is, so the user can always go back.
  - **Allowed:** looking (`git status`, `log`, `diff`, `show`, `fetch`); `git add` and `git commit` (a new commit on top, only the files of this change); `git push origin main`, plain; `git pull --ff-only` (only takes GitHub's new commits when nothing here clashes).
  - **Never:** `--force` or `-f` on anything (push included, and `--force-with-lease`); `commit --amend`; `rebase`; `reset` of any kind; `revert`, `cherry-pick` or `merge` unless the user asks for that one; deleting or moving a branch or tag (here or on GitHub); `checkout`, `restore`, `clean` or `stash` that throw away changes not yet committed; rewriting history (`filter-branch`, `filter-repo`); `gc`/`prune`; changing git's settings or the remote.
  - **When git says no** (a push refused because GitHub has commits this PC doesn't, a pull that isn't a fast-forward, a clash): stop, say what it said, and ask. Never try something stronger to get round it.
