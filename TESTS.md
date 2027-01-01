# Automatic tests
Some things in this repo depend on other people's websites, which can change without warning. So GitHub checks them for us, using **GitHub Actions**: small jobs that GitHub runs on its own computers, on a timetable or when we push. Nobody needs to install anything or leave a computer on.

Each job's instructions are a file in [.github/workflows/](.github/workflows/). Results are on the repo's **[Actions tab](https://github.com/mtg101/CCC/actions)**.

Back to the [README](README.md).

# scratch-checkpoints tests
Check the [scratch-checkpoints skill](.claude/skills/scratch-checkpoints/README.md) still works. There are two tests, and GitHub runs both together:

| Test | What it checks | How long |
|---|---|---|
| **Download test**, [tests/test_fetch.py](.claude/skills/scratch-checkpoints/tests/test_fetch.py) | The skill can still download Raspberry Pi's Scratch courses. | About a minute |
| **Build test**, [tests/test_build.py](.claude/skills/scratch-checkpoints/tests/test_build.py) | The skill can still make checkpoint files that really play. | A few minutes |

The workflow is [.github/workflows/scratch-checkpoints.yml](.github/workflows/scratch-checkpoints.yml).

## What the download test checks
It downloads two real courses:
- **Nature Rover**, an older-style course, with its starter project on the Scratch website.
- **Boat Race**, a newer one-screen course, with its starter project kept on GitHub.

For each one, it checks that:
- enough steps arrived, and they contain Scratch blocks;
- a step title we know about is there;
- the starter project (and Boat Race's finished project) arrived and has sprites in it.

## What the build test checks
It does everything a teacher would ask the skill to do, for two real courses (**Nature Rover** and **Puzzle Room**), using the finished examples in the skill's `examples/` folder:
1. downloads the course;
2. builds a checkpoint file for every step (10 files in all);
3. **plays every file** in the real Scratch engine, in a hidden browser: pressing arrow keys, clicking sprites, and checking positions, scores, costumes and what's touching what (about 160 checks);
4. breaks one file on purpose and checks the checks catch it, so we know a pass really means something.

It also makes a **screenshot page** (`gallery.html`): a picture of every checkpoint just after the green flag, so you can see what each step looks like without opening Scratch.

Both tests end with `OK`, or `FAILED` and a list of what went wrong.

## When they run
- **Every Monday at 6am** (UK time in winter, 7am in summer). This catches changes on Raspberry Pi's or Scratch's side.
- **When a push changes the skill** (anything in `.claude/skills/scratch-checkpoints/`, or the workflow file). This catches us breaking it.
- **By hand, any time:** on the [Actions tab](https://github.com/mtg101/CCC/actions), pick **scratch-checkpoints tests** on the left, then **Run workflow**.

Pushes that only change course pages don't run them.

## What happens in a run
1. GitHub starts two fresh Linux computers, one for each test.
2. It copies this repo onto them and installs Python. For the build test it also installs Node and the skill's packages, and uses the Google Chrome those computers already have.
3. They run the tests, downloading from Raspberry Pi, GitHub and Scratch.
4. The computers are thrown away. Nothing in the repo is changed (the jobs can only read it). The build test's screenshots and checkpoint files are kept for 90 days (see below).

GitHub gives each run a temporary pass so its downloads from GitHub don't hit the limit GitHub puts on anonymous use.

## Seeing the results
On the [Actions tab](https://github.com/mtg101/CCC/actions), each run shows a **green tick** (passed) or a **red cross** (failed). Click a run to see the two tests (**test-fetch** and **test-build**). Click one, then its main step, to see everything it printed.

**The screenshots and checkpoint files:** on the run's page, scroll down to **Artifacts** and download **checkpoints** (about 2 MB; you need to be signed in to GitHub). Unzip it and:
- open `gallery.html` to see a screenshot of every checkpoint;
- to try a checkpoint yourself, find its .sb3 file in `nature-rover/out` or `puzzle-room/out`, then in [Scratch](https://scratch.mit.edu/projects/editor/) use **File > Load from your computer**. Each run builds them fresh from that week's Raspberry Pi course.

## If one fails
GitHub emails you: for a push, whoever pushed; for the weekly run, whoever last changed the workflow file. Then:
1. **Open the failed run** and read the `FAILED` list at the end.
2. **Run it again by hand.** If it passes this time, it was a blip (a website briefly down), and there's nothing to fix. The download waits and tries twice more by itself when GitHub's file server says it's busy (like "HTTP Error 503"), so a blip has to last a while to fail the test.
3. **Still failing?** Usually Raspberry Pi or Scratch has changed something:
   - **A course moved or was renamed.** Check the course still opens on projects.raspberrypi.org, and that its source is still on GitHub at `github.com/raspberrypilearning/<course name>`.
   - **They changed how courses are stored.** `lib/fetch_course.py` needs updating to match.
   - **A course changed on purpose** (new step names, a renamed starter project). Update what the download test expects, in the `COURSES` list at the top of `tests/test_fetch.py`.
   - **Only the build test fails:** the course's starter or sprites changed, so the example's `build.py` or `tests.js` (in `examples/<course>/`) needs updating to match. Or a Scratch package update broke something: the skill's `package.json` and `package-lock.json` show what changed.
4. **Check your fix on your own computer** before pushing (see below). Pushing it runs the tests on GitHub again.

Claude Code can do steps 3 and 4 for you: ask it to "find out why the scratch-checkpoints tests are failing".

## Running them on your own computer
From the top of the repo, with Python 3 installed:
```
python3 .claude/skills/scratch-checkpoints/tests/test_fetch.py
python3 .claude/skills/scratch-checkpoints/tests/test_build.py
```
(On Windows, `python` instead of `python3`.) The build test also needs Node and the skill set up (see [Installing Python and Node](Intro%20Scratch%20Course/starter_projects.md#installing-python-and-node)). It prints where its screenshot page is when it finishes.

## If the weekly runs stop
GitHub pauses scheduled runs in a public repo after **60 days with no commits**, and emails a warning first. To turn them back on, go to the Actions tab, pick the workflow, and click **Enable workflow**.

# micro:bit code tests
Checks **every piece of Python** on [micro:bits: Blocks to Python](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md)'s and [micro:bits: micro:bit to Pico](Microbit/2%20-%20Microbits%20-%20Microbit%20to%20Pico/README.md)'s pages (its own two weeks, and the [parked](Microbit/2%20-%20Microbits%20-%20Microbit%20to%20Pico/python_hackers/README.md) weeks of Python Hackers, which it was until 1 January 2027) still works, in the real editors students use: [MakeCode](https://makecode.microbit.org/) (Blocks to Python's Weeks 3 and 4) and [python.microbit.org](https://python.microbit.org/) (Blocks to Python's Weeks 5 and 6, and all of micro:bit to Pico's micro:bit pages), in a hidden browser. Week 6's [tests page](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/tutorials/w6_tests.md) tells students about it: the course's own code gets automated tests, like real programs do.

The test is [Microbit/tools/code_tests/test_code.js](Microbit/tools/code_tests/test_code.js), its cases are in [cases.js](Microbit/tools/code_tests/cases.js) (Blocks to Python) and [hackers_cases.js](Microbit/tools/code_tests/hackers_cases.js) (micro:bit to Pico and the parked Python Hackers weeks: the file keeps its old name), and the workflow is [.github/workflows/microbit-code.yml](.github/workflows/microbit-code.yml). About 150 cases, about 10 minutes on Kuro's PC (December 2026): each editor page is loaded once and reused, and it waits for the editors' own signals rather than fixed pauses.

## What it checks
- **Every code block on the course's pages has a test.** It finds every ` ```python ` block on the pages, and fails if one has no case in `cases.js` or `hackers_cases.js` (so new code can't go untested), or if a case names a block that's gone. (micro:bit to Pico's `oled_sessions_notes.md` is skipped: an old planning note, not a page students use.)
- **The finished code pages match.** Weeks 3 to 6's finished code pages (`tutorials/w3_finished_code.md` to `w6_`: each tutorial's program, to copy and paste) are written by `make_finished_code.js` from the tested cases listed in `finished.js`. Their code isn't tested again: the test checks each page is exactly what the script would write now.
- **MakeCode (Weeks 3 and 4):** each program gets no red squiggle, then flips to Blocks with nothing left as a grey `<python code>` block (except a few Week 4 programs that Blocks can't show, like `range(1, 13)`, and that their pages never flip: those are marked `grey: true`, and must go grey). This check didn't work until 23 December 2026 (MakeCode writes `<python code>` with non-breaking spaces, and it keeps hidden block canvases with earlier programs in them, so only the one on show counts). A busy page now and then greys code that's fine, and a slow one (GitHub's) can read clean before the grey block's drawn, so an answer the case didn't expect is checked again in a brand new project. Fixing it found those Week 4 programs and the robot guide's MakeCode code, now written the way its blocks are. Week 3's bug hunt has one on purpose too: `Button.B` in A's line. Where a page shows the Python MakeCode writes from blocks (the dice, Guess the Python), flipping back must give the same lines. The bug hunt's broken programs must get a red squiggle.
- **python.microbit.org (Weeks 5 and 6):** each program gets no red underline in the editor, and runs in its simulator without stopping on an error.
- **micro:bit to Pico, and the parked Python Hackers weeks in its `python_hackers/` folder:** the same, with the course's three drivers (`drivers/oled.py`, `robot.py`, `ir.py`) added to the project, the way students get them from the starter. The simulator has none of the parts, so the screen driver prints what would be on the screen, which the test reads ("Screen: Hello!"), and the robot driver prints what the wheels and headlights would do ("Wheels: 50 50"); infrared hears nothing, the robot's distance is 0, and every pin reads 0. So it checks the code and its logic (the robot drives when told, the safe opens for ABBA, the rolling code refuses a replay, Bob reads Alice's message, the alarm arms and disarms), not the parts. **The starter matches the drivers:** it reads `drivers/hackers.hex` and checks the drivers inside are the files in `drivers/` (if not, run `node make_starter.js`).
- **Kuro's robot demos** (`robot/check_robot.py`, `line_follower.py`, `stop_before_hand.py`): not on a page, so their cases read the files. Each runs with A and B pressed, and must drive the wheels it should.
- **The robot guide in MakeCode:** its remote control in Blocks (`robot/keyestudio_robot.md`) needs Keyestudio's **Mini Car** extension, which isn't in MakeCode's list: the test pastes its GitHub address into the extensions search and picks it, then checks the program as above (no red squiggle, and it flips to Blocks). A case's `extension` can be a name, or `{ search, title }` for one found by its address.
- **The answers:** where a page says what code will do, it runs it and checks: Week 4's read-the-code answers (10; 0, 1, 2; fish; 10; 25), the combo score, `2 ** 100`, the talking 8-ball's answers, `All tests passed` in Week 6, and so on. It presses the simulator's buttons, shakes it, and sends it radio messages. What a program would show on the lights is written to serial instead, so the test can read it.
- **Programs built from a page's pieces:** Week 6's detector is put together step by step, as its tutorial says, and the finished code page shows what that makes.
- **The challenges:** an answer to each challenge that asks for new code, using the names the page suggests (`range(4, -1, -1)`, `led.unplot`, `global speed`...).

It can't check the real micro:bit (sensors, sound, radio range, the light strip): that's [device_tests.md](Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/device_tests.md), by hand. For micro:bit to Pico's parts and drivers, it's its own [device tests](Microbit/2%20-%20Microbits%20-%20Microbit%20to%20Pico/device_tests.md). Nothing tests Pico code yet: the course's Pico weeks aren't written, and the simulator doesn't do Picos (see [PLAN.md](PLAN.md)).

## When it runs
- **Every Monday at 6:30am** (UK time in winter). The editors are Microsoft's and the Micro:bit Educational Foundation's websites, so they can change without us pushing anything.
- **When a push changes the courses' pages** (any `.md` in `Microbit/1 - Microbits - Blocks to Python/` or `Microbit/2 - Microbits - Microbit to Pico/`), micro:bit to Pico's drivers, the tests, or the workflow file. This catches a typo in a page's code.
- **By hand, any time:** on the [Actions tab](https://github.com/mtg101/CCC/actions), pick **micro:bit code tests**, then **Run workflow**.
- **Only one at a time:** a new push stops a run that's still going for an older one (it shows as cancelled, not failed), so only the latest commit gets a result.

## If it fails
1. **Open the failed run** and read the `FAILED` list at the end: each line names the case and what went wrong (a squiggle's message, what the program showed and what was expected). If a case got stuck, a screenshot of the editor is kept under **Artifacts** (**stuck**).
2. **"the editor didn't respond":** run it again by hand. A website being slow is a blip; every case already gets three tries, each on a fresh page (MakeCode's simulator sometimes sticks on "Starting the simulator"; the test gives up on a stuck one after 30 seconds).
3. **A code block with no test:** someone added code to a page. Add a case for it to `cases.js` or `hackers_cases.js` (copy one like it).
   **The starter doesn't match the drivers:** a driver changed. Run `node make_starter.js` and commit the new `drivers/hackers.hex`.
4. **A finished code page out of date:** a tutorial's code changed. Run `node make_finished_code.js` in `Microbit/tools/code_tests/` and commit the pages it rewrites.
5. **Anything else:** either the page's code is wrong (fix the page: that's what the test is for), or an editor changed how it works (fix the case, or `editors.js` if the editor's buttons moved). Claude Code can do this: ask it to "find out why the micro:bit code tests are failing".

## Running it on your own computer
With Node installed, from `Microbit/tools/code_tests/`: `npm install` once, then `node test_code.js` or `node test_code.js "Week 4"` (only the cases whose name has "Week 4" in it). It uses Edge or Chrome, hidden, with three MakeCode pages and two python.microbit.org pages working side by side. It ends with `OK`, or `FAILED` and the list.

**It only runs what changed.** On your computer, each case that passes is remembered (in `_passed.json`, which git ignores), with its code and its checks. Next time it's skipped, unless its code or checks changed, or the test tools did (`test_code.js`, `editors.js`, or micro:bit to Pico's drivers). So after changing a page's wording, nothing runs; after changing one program, only its cases do. `node test_code.js --all` runs every case anyway (do that if you think an editor's website has changed). On GitHub, every case always runs.

# Short links
Publishes the short links in [SHORT_LINKS.md](SHORT_LINKS.md) (like mtg101.github.io/CCC/nov26-5) on GitHub Pages: each handout as a web page, where every link opens in a new tab, plus its `/tv` page, both with the page's QR code (made by the build, with the `segno` library). Pages a handout links to (a course's README, a guide) are built too, with their pictures. It also publishes the **take-your-code-home page** at [mtg101.github.io/CCC/code](https://mtg101.github.io/CCC/code) (from [Microbit/tools/take_home/](Microbit/tools/take_home/), with micro:bit to Pico's starter `hackers.hex` beside it, for code that needs its drivers), after testing its packing: every piece of Python on Blocks to Python's Weeks 5 and 6 and on micro:bit to Pico's pages (the parked ones too) goes into its links and back out, letter for letter, at every QR code size, and a long made-up program is split and joined again (`test_take_home.js`, which also says how many QR codes each program needs). Otherwise it's not really a test, but it does check every link: it goes red if a short link points at a file that doesn't exist (moved or renamed), a short name is used twice, or a handout (or a page it links to) links to a file that doesn't exist.

The workflow is [.github/workflows/short-links.yml](.github/workflows/short-links.yml), and it runs [.github/scripts/build_short_links.py](.github/scripts/build_short_links.py).

**When it runs:** when a push changes any Markdown page, picture or starter (`.hex`), or the take-home page (or the script, its `requirements.txt`, or the workflow). It can also be run by hand from the Actions tab.

**Running it yourself:** `pip install -r .github/scripts/requirements.txt`, then `python .github/scripts/build_short_links.py _site` from the top folder, and open `_site/<short name>/index.html` in a browser. (Don't commit `_site`.) The take-home page's test: `node Microbit/tools/take_home/test_take_home.js` (Node 18 or newer; `--all` lists every program); the page itself opens straight from `Microbit/tools/take_home/index.html`.

**If it fails:** the log says which row or link is wrong (or, for the take-home page, which program didn't come back the same). A broken link in a page: fix the link and push. A wrong row: fix the path in SHORT_LINKS.md (if a page was moved, point the short name at its new place, don't make a new name) and push. Until then, the links already published keep working as they were.

# Adding another test
1. Write a script that checks something and **exits with an error** if the check fails (Python: `sys.exit(1)`).
2. Copy [scratch-checkpoints.yml](.github/workflows/scratch-checkpoints.yml) to a new file in `.github/workflows/`. Change its `name`, the `paths` it watches, and the `run` line to run your script.
3. Add a section to this page.
