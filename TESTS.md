# Automatic tests
Some things in this repo depend on other people's websites, which can change without warning. So GitHub checks them for us, using **GitHub Actions**: small jobs that GitHub runs on its own computers, on a timetable or when we push. Nobody needs to install anything or leave a computer on.

Each job's instructions are a file in [.github/workflows/](.github/workflows/). Results are on the repo's **[Actions tab](https://github.com/mtg101/CCC/actions)**.

Back to the [README](README.md).

# scratch-checkpoints download test
Checks the [scratch-checkpoints skill](.claude/skills/scratch-checkpoints/README.md) can still download Raspberry Pi's Scratch courses. The skill can't make starter or catch-up projects without them.

- **The test:** [tests/test_fetch.py](.claude/skills/scratch-checkpoints/tests/test_fetch.py)
- **The workflow:** [.github/workflows/scratch-checkpoints.yml](.github/workflows/scratch-checkpoints.yml)

## What it checks
It downloads two real courses:
- **Nature Rover**, an older-style course, with its starter project on the Scratch website.
- **Boat Race**, a newer one-screen course, with its starter project kept on GitHub.

For each one, it checks that:
- enough steps arrived, and they contain Scratch blocks;
- a step title we know about is there;
- the starter project (and Boat Race's finished project) arrived and has sprites in it.

It ends with `OK`, or `FAILED` and a list of what's missing.

## When it runs
- **Every Monday at 6am** (UK time in winter, 7am in summer). This catches changes on Raspberry Pi's side.
- **When a push changes the skill** (anything in `.claude/skills/scratch-checkpoints/`, or the workflow file). This catches us breaking it.
- **By hand, any time:** on the [Actions tab](https://github.com/mtg101/CCC/actions), pick **scratch-checkpoints download test** on the left, then **Run workflow**.

Pushes that only change course pages don't run it.

## What happens in a run
1. GitHub starts a fresh Linux computer.
2. It copies this repo onto it and installs Python.
3. It runs the test, which downloads the two courses from Raspberry Pi, GitHub and Scratch.
4. The computer is thrown away. Nothing is saved, and nothing in the repo is changed (the job can only read it).

It takes about a minute. GitHub gives each run a temporary pass so its downloads from GitHub don't hit the limit GitHub puts on anonymous use.

## Seeing the results
On the [Actions tab](https://github.com/mtg101/CCC/actions), each run shows a **green tick** (passed) or a **red cross** (failed). Click a run, then **test-fetch**, then the **Download two courses and check them** step to see everything it printed.

## If it fails
GitHub emails you: for a push, whoever pushed; for the weekly run, whoever last changed the workflow file. Then:
1. **Open the failed run** and read the `FAILED` list at the end.
2. **Run it again by hand.** If it passes this time, it was a blip (a website briefly down), and there's nothing to fix.
3. **Still failing?** Usually Raspberry Pi has changed something:
   - **A course moved or was renamed.** Check the course still opens on projects.raspberrypi.org, and that its source is still on GitHub at `github.com/raspberrypilearning/<course name>`.
   - **They changed how courses are stored.** `lib/fetch_course.py` needs updating to match.
   - **A course changed on purpose** (new step names, a renamed starter project). Update what the test expects, in the `COURSES` list at the top of `tests/test_fetch.py`.
4. **Check your fix on your own computer** before pushing (see below). Pushing it runs the test on GitHub again.

Claude Code can do steps 3 and 4 for you: ask it to "find out why the scratch-checkpoints download test is failing".

## Running it on your own computer
From the top of the repo, with Python 3 installed:
```
python3 .claude/skills/scratch-checkpoints/tests/test_fetch.py
```
(On Windows, `python` instead of `python3`.)

## If the weekly runs stop
GitHub pauses scheduled runs in a public repo after **60 days with no commits**, and emails a warning first. To turn them back on, go to the Actions tab, pick the workflow, and click **Enable workflow**.

# Adding another test
1. Write a script that checks something and **exits with an error** if the check fails (Python: `sys.exit(1)`).
2. Copy [scratch-checkpoints.yml](.github/workflows/scratch-checkpoints.yml) to a new file in `.github/workflows/`. Change its `name`, the `paths` it watches, and the `run` line to run your script.
3. Add a section to this page.
