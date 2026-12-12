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
2. **Run it again by hand.** If it passes this time, it was a blip (a website briefly down), and there's nothing to fix.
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

# Short links
Publishes the short links in [SHORT_LINKS.md](SHORT_LINKS.md) (like mtg101.github.io/CCC/nov26-5) on GitHub Pages: each handout as a web page, where every link opens in a new tab, plus its `/tv` page. Pages a handout links to (a course's student page, a guide) are built too, with their pictures. Not really a test, but it does check every link: it goes red if a short link points at a file that doesn't exist (moved or renamed), a short name is used twice, or a handout (or a page it links to) links to a file that doesn't exist.

The workflow is [.github/workflows/short-links.yml](.github/workflows/short-links.yml), and it runs [.github/scripts/build_short_links.py](.github/scripts/build_short_links.py).

**When it runs:** when a push changes any Markdown page or picture (or the script, its `requirements.txt`, or the workflow). It can also be run by hand from the Actions tab.

**Running it yourself:** `pip install -r .github/scripts/requirements.txt`, then `python .github/scripts/build_short_links.py _site` from the top folder, and open `_site/<short name>/index.html` in a browser. (Don't commit `_site`.)

**If it fails:** the log says which row or link is wrong. A broken link in a page: fix the link and push. A wrong row: fix the path in SHORT_LINKS.md (if a page was moved, point the short name at its new place, don't make a new name) and push. Until then, the links already published keep working as they were.

# Adding another test
1. Write a script that checks something and **exits with an error** if the check fails (Python: `sys.exit(1)`).
2. Copy [scratch-checkpoints.yml](.github/workflows/scratch-checkpoints.yml) to a new file in `.github/workflows/`. Change its `name`, the `paths` it watches, and the `run` line to run your script.
3. Add a section to this page.
