# Vibe Coding and Proper Development: a course sketch
A first sketch of the six weeks, and the thinking behind them. Not a course yet: no handouts or short links until the open questions in [PLAN.md](../../PLAN.md#vibe-coding-and-proper-development) are settled. Back to the [README](README.md) · For families: [families.md](families.md) · The bank of tips, examples and tools it draws on: [IDEAS.md](../IDEAS.md#vibe-coding-and-proper-development).

## The next step up
Vibe coding feels like the next natural step in programming, not something completely new. Every step so far has let programmers work at a higher level and trust the layers underneath:
- In **assembly language** you tell the chip exactly what to do, one instruction at a time.
- In **C** you write `if`, `else` and loops, and trust the compiler to turn them into the chip's machine code.
- In **Java** most programmers never look at the bytecode their code becomes. They don't think about how that runs on the operating system, perhaps inside a Docker container, on a virtual machine, on a real chip that breaks each instruction into even smaller steps (microcode) before it runs.
- **Vibe coding** moves up one more level: you say what you want, and trust the AI to write the code.

**But you still have to know how to develop.** Each step made the easy part easier, and the hard part stayed:
- **Assembly language** is easy until it has to run fast.
- **C** is fine until you have to manage the memory yourself.
- **Java** looks after the memory, but your program still has to cope when thousands of people use it at once.
- **Vibe coding** is the same. Getting something to work once is easy. Making it right, testing it, making it cope with lots of users, documenting it, and changing it without breaking what worked yesterday are still your job. You need to know how to do that, or at least how to ask the AI to do it properly.

## The three amigos
**Good software needs three people's thinking, and when you vibe code, you're all three.** Real development teams talk each new feature through before anyone builds it, with three people who each ask a different question. They're called the **three amigos**:
- **Product** (the customer, or the person who knows what it's for): *what* should it do, and why? What problem does it solve? How will we know it's done?
- **Developer:** *how* will we build it? And the questions nobody else thinks to ask: how could someone cheat or break it? What if lots of people use it at once? When it goes wrong, how will we find out why? Can we go back?
- **Tester:** *what could go wrong, and how will we know it works?* What exactly do we check, every time?

Each one spots things the other two miss. Leave out product and you build the wrong thing; leave out developer and it works today and falls over tomorrow; leave out tester and nobody notices until a player does.

The AI is a very fast typist for the developer, but it won't ask any of the three amigos' questions unless you make it. It agrees with whatever you say, and it says its own work is fine. So the three jobs are still the students', and this course practises all three on every change. (Requests to try for each hat are in [IDEAS.md](../IDEAS.md#vibe-coding-and-proper-development).)

## Let the computer do the checking
Real teams don't check by hand what a computer can check for them. Once a test is written down, GitHub can run it on every change, by itself, for ever. By the end of the course the class game has the same automation as a real open-source project:
- **Automated tests on every pull request:** a green tick or a red cross, and nothing is merged without the green tick (from week 3).
- **Automatic publishing:** merge a release into `main`, and a minute later the new version is on the internet (week 6).
- **Documents that write themselves:** a "how the game works" page built from the comments in the code, and release notes written from the merged pull requests (week 6).

That's why a class of vibe coders can keep changing one game without breaking it.

## Open source, all the way through
The class game is **open source** in a public repo, and that's part of the lesson, not just where the code lives. Like all our courses, it's not only the coding: it's how people build things together, and doing it safely. A piece each week:
- **Week 1: we're open source.** The repo is public: anyone can read it. Why people share (Scratch, MakeCode, MicroPython and the club's own courses are all built that way), and what that means for us: nothing personal, team names only.
- **Week 2: contributing.** Pull requests are how anyone contributes to an open project, and reviews are kind: "not yet, because..." (the class's code of conduct, in one line).
- **Week 4: licences and attribution.** "Public" doesn't mean "free to take": a licence says what others may do. **Permissive** ones like MIT (do anything, just keep the credit, even lock it up in your own closed product) against **copyleft** ones like the GPL and Creative Commons ShareAlike (do anything, but what you make from it must stay just as open; the club's own [licences](../../README.md#licence-open-source-and-copyleft) are copyleft). The class picks the game's licence. Borrow a picture or sound from a free library: read its licence, and credit it on the game's credits page. And when there's no licence, only a friendly "yes, go ahead": that's permission, not a licence, so say exactly what was agreed and no more, credit them, and ask them to put it in writing (the club's own example: [Tom's skill](../../README.md#licence-open-source-and-copyleft)).
- **Week 5: safe in public.** No **secrets** in a public repo (passwords, keys): GitHub scans every push and blocks one. Anyone can send a pull request, so the tests and the teacher check a stranger's like anyone else's, and a workflow never hands its secrets to a pull request from someone's copy (a fork).
- **Week 6: give it away.** The release is out there for anyone to play, copy and improve. Credits say who made what (team names), what was borrowed, and that AI helped write it. Students leave knowing how to start their own open project, and how to contribute to someone else's.

## Where it lives: a web app on GitHub Pages, open to everyone
Whatever the class decides to make, it's published on **GitHub Pages**, from the same public repo everyone works in. So it's a **web app**, and two real-world realities come with that, for the class to discuss as a group, not just for the teacher to know.

**1. The platform shapes what we can build.** Every real project has limits from where it runs. GitHub Pages only serves files (HTML, CSS, JavaScript, pictures, sounds) to the player's browser:
- **No server and no database:** a high-score table shared by everyone, logins, chat between players, or saving to "the cloud" can't be done on GitHub Pages alone. Everything happens in the player's own browser (it can remember a player's own best score on their own device).
- **No secrets:** everything the game uses is sent to every player, so a password or key in the code is public. (Same lesson as the repo.)
- **Size and traffic limits:** about 1 GB for the site and 100 GB of traffic a month: plenty for a small game, but no huge videos.
- **Not for selling things or taking payments.**

So some tickets will hit a wall: "a world high-score table" gets "not on GitHub Pages: here's why, and here's what we could do instead". Working out what fits the platform, or what a bigger platform would cost, is real product and developer thinking. It's the same at work for grown-up developers: in Kuro's job, the company's platform decides which traffic director (a Kubernetes "ingress controller") his team can use, and the only way it can share players out between servers is taking turns ("round robin"). You build the best thing you can inside the limits you're given, and argue for better ones when it matters.

**2. Everyone can see it, as it's made.** Families can watch the game grow, release by release, at its link. So can anyone else on the internet, and the code too. So, as a group, in week 1 and whenever a ticket raises it:
- **What should never go in?** Anything personal: real names, photos, voices, where we live or go to school. Anything we wouldn't want a stranger (or a future employer) to see: it's public, and copies can last even after we delete it.
- **It speaks for us:** the club's name is on it. Is everything in it kind, and OK for anyone of any age to see?
- **The players are strangers too:** don't collect anything about them (no asking for names or emails); make it work for as many people as we can (on a phone, with a keyboard, with colours everyone can tell apart).
- **Strangers will have opinions:** comments and suggestions from people we don't know. Who answers, and how? (Interaction limits keep it to the class during the course.)
- **What happens after the course?** It stays up, as a record of what the class made. The licence says what others may do with it.

These go into the three amigos meeting as a fourth question for every ticket: **"is this OK for anyone in the world to see, and does it work on GitHub Pages?"**

## How it would run
- **One shared game,** in one public GitHub repo for the class, owned by the club (not anyone's own account). A single web page (one HTML file, a few hundred lines), so every AI change comes back in a minute or two. It's run with **Gitflow,** the branching model many real teams use, so a class of vibe coders can work on one game at once:
  - **`main`** is the released game, the one families play. Nobody changes it directly.
  - **`develop`** is where the next version comes together. Every week starts from it.
  - **Feature branches:** each team's change gets its own branch off `develop`, named after the team and its ticket (`feature/foxes-double-points`), and comes back as a pull request into `develop`.
  - **Release branches:** at the end of each class the teacher makes a release: a `release/` branch from `develop`, last checks, then merged into `main` and tagged with a version (v0.1, v0.2, ... v1.0 in week 6). Families can play each week's version.
  - **Hotfix branches:** a bug found in the released game gets fixed on a `hotfix/` branch off `main`, merged into both `main` and `develop`.
  - The teacher draws it on the board in week 2 and keeps it up all course: students can point to where their change is.
- **Teams of three, one hat each.** Every team is a three amigos team, with a team name (never real names). For each change, one student is **product** (writes the ticket: what, why, and "done means..."), one is **developer** (says how, tells the assistant what to ask the AI, reads the code that comes back) and one is **tester** (writes the checks before the change is made, then tries them). **Hats move round** with every change, so everyone wears all three. Paper hat cards on the table help. A team of two: the developer is also tester. Four teams of three fills a class of 12.
- **The three amigos meet first:** before any change is asked for, the team spends two minutes on its card: product's "what and why", developer's "how, and what could go wrong", tester's "how we'll check", and all three: "is this OK for anyone in the world to see, and does it work on GitHub Pages?" Only then does anyone ask the AI.
- **Adult assistants drive the AI and GitHub in class:** one per table of two teams, so nobody queues for one screen. Claude is 18+ and GitHub 13+, so no student needs an account at the club. **Teenage assistants** can't drive Claude either, so they join in as part of the class, and learn too: they coach a team through its three amigos meeting, review pull requests, and take a hat themselves.
- **Pull requests, with robots and people checking them:** every change goes on the team's feature branch and becomes a pull request. From week 3, GitHub runs the automated tests on it (a green tick or a red cross, in a minute or two). Then the people check: the teacher shows a few on the big screen (read the diff, try it, "does it do what the ticket said? Did it break anything?"), and assistants review the rest at the tables. A red cross, or "not yet, because...", sends it back to the team. This is checking the class game, not show and tell: everyone's change is part of the same game.
- **Only the teacher merges,** and only with a green tick: GitHub's branch protection enforces both.
- **Every week starts from `develop` as it was merged,** so a team's broken week 2 never stops their week 3.
- **Between classes, students make their own feature branches and pull requests:** they pick a ticket from the board, vibe code it at home on a feature branch, and open a pull request into `develop`, reviewed next class like everyone else's. What families need for this (the course fee, an adult with an AI coding agent, a GitHub account) is in [families.md](families.md). The class still has to work for a student who couldn't do anything at home one week.
  - **At home works like class: the adult types, the student decides.**
  - **From a fork:** the club's repo is public, so anyone can copy it (fork it) and send a pull request from their copy, with no need for the club to add anyone's account. Branch protection still means only the teacher merges.
  - **No real names:** usernames and pull requests in the club's repo shouldn't show anyone's real name (the adult may need a username of their own for this).
  - **Week 1 hands out a "making a pull request at home" sheet** for students and their adults: setting up Claude Code with GitHub, making a feature branch, and sending the pull request.
- **The two-minute rule:** if one AI change takes more than about two minutes, the game is too big or the AI is being asked for too much at once. The automated tests run on GitHub, not in the AI, so they don't slow it down. While the AI works, the tester writes the checks and product writes the next ticket.
- **A prompt notebook** all course: every request that worked well gets written down. Students leave with their notebook and a game on the internet.

## The six weeks (a sketch)
Each week: a **Start here** that has something working in the first 10 minutes, a **Today** list of 3 or 4 steps (a good hour), and **More** for anyone who finishes.

| Week | Title | Hat in focus | Start here | Today | More | Developer habit | AI tips |
|---|---|---|---|---|---|---|---|
| 1 | **Wish it into existence** | Meet the three amigos | As students arrive, a 5-minute show of what one person can vibe code: Techno:bit's tracker live, KTBT and WAISAD as short clips. Then the class picks a simple game (click the target, get a point) and the teacher asks the AI for it on the big screen | 1. Play it. 2. Meet the three hats: each team makes one tiny change (a colour, a sound, a speed). 3. Save it: a commit, and the history. The teacher releases v0.1: it's live at a link. 4. It's live and open source: anyone on the internet can see the game and its code as it's made. As a group: what does that mean, and what should never go in? ([where it lives](#where-it-lives-a-web-app-on-github-pages-open-to-everyone)) | Different AIs do different jobs ([families.md](families.md#different-ais-do-different-jobs)): KTBT uses three. What did the person do, and what did the AI do? | **Commits and the history**; `main` and `develop` set up | Never paste passwords, addresses or anyone's details into an AI. Context first |
| 2 | **Read the code, then change it** | Developer | Find the number that sets the speed, change it by hand, see what happens | 1. The Gitflow picture on the board. 2. Each team's first change on its feature branch: the developer explains it to the team before it's asked for. 3. A pull request into `develop`: read the diff, what exactly changed? Review kindly. 4. Peek inside the game with the browser's developer tools (F12) | Change something by hand, with no AI | **Gitflow: feature branches, diffs and pull requests**; release v0.2 | "Explain the bit that moves the target." Say what not to touch |
| 3 | **The AI is wrong sometimes** | Tester | Ask for something tricky, and spot what's broken | 1. Describe the bug well ("the score goes up twice when I click", not "it's broken"). 2. Write the game's test checklist. 3. On the big screen, the AI turns the checklist into **automated tests** and a **GitHub workflow** that runs them on every pull request. Break the game on purpose: red cross. Fix it: green tick. 4. From now on each team's tester adds a test with every change | Make a bug on purpose: do the tests catch it? If not, write the test that would | **Automated tests on every pull request** (continuous integration): no green tick, no merge | It wants to agree with you. "How sure are you?" Work out the cause before fixing. Go back to the last save that worked |
| 4 | **Say exactly what you mean** | Product | One student writes instructions for a drawing, another draws exactly what's written. Hilarity | 1. Turn the class's ideas and bugs into tickets (GitHub issues) with what, why, and **"done means..."**: the tester's checks, written first, which become the tests. Some won't fit GitHub Pages (a world high-score table): why not, and what could we do instead? 2. Each team picks a ticket and holds its three amigos meeting. 3. Borrow a picture or sound from a free library: read its licence, credit it. 4. The class picks the game's own licence | Write a CONTRIBUTING guide (how to send a change, on one page) with the AI | **Tickets, specs and checks written first; licences and attribution** | "Make it more fun" doesn't work. Ask the AI what to ask. One thing at a time |
| 5 | **Clashes** | Developer | Two teams change the same line, on purpose | 1. Sort the merge conflict out on the big screen: update the feature branch from `develop`, fix the clash there, and the tests catch what it broke. 2. Why long-lived branches clash more, and small pull requests merged often clash less (the idea behind trunk-based development, the other way teams work). 3. The developer's questions: how could someone cheat at our game? Each answer becomes a ticket and a test. 4. Safe in public: secrets, and strangers' pull requests | What if it crashes? Ask the AI to add logging | **Merge conflicts**; keeping feature branches small and up to date | Ask for options, not an answer. "How could someone cheat at this?" |
| 6 | **Ship it** | All three | The game's documents page and release notes are already set up (the assistants add those workflows before class). On the big screen, the AI writes the last one: **publish the game by itself** whenever a release is merged into `main` and the tests pass | 1. Last tickets from the board: each team's pull request adds its part to the README (how to play, how it works). 2. **Release v1.0** the Gitflow way: a release branch, last checks, merge into `main`, tag it. Watch it publish, with its documents page and release notes. 3. Open it on a phone. A bug in the live game? A **hotfix**. 4. Look back through the history: who added what, what broke, how the tests caught it | How this club's own courses were made with an AI ([the story](../IDEAS.md#vibe-coding-and-proper-development)) | **Releases, hotfixes, automatic publishing and documents** | Keep your prompt notebook. Fresh chat with a summary |

Students show their families the game at pickup, from the link.

**The fallback:** if the AI's workflow doesn't work first time on the big screen (it might not: good lesson), the assistants have a working one ready on a branch, tried in the dry run.

**More, any week:** ask the AI to explain a line you don't understand; write the test first, then get the AI to make it pass; make it work on a phone (and test it on a phone-sized screen); ask the AI to write a check that nags about messy code (a linter) and add it to the workflow; get the AI to build you a tool (a page of sliders to try jump heights before changing the game).

## What we'd need
Rough, to cost properly in a BOM if the course goes ahead:
- **Laptops with a browser** (the club's), and the big screen.
- **Claude Code (on Claude Pro)** for the teacher and each adult assistant driving it in class. Who pays for those is a question in PLAN.
- **For each student, at home** (paid by families, not the club, on top of the course fee): an adult with an AI coding agent for two months (Claude Pro, about £36, checked December 2026) and a GitHub account (free). All set out in [families.md](families.md).
- **A GitHub organisation for the club,** with a repo per course run, branch protection on `main` and `develop` (teacher merges, green tick needed), GitHub Actions for the tests, publishing and documents, and GitHub Pages. The repo is public (it's open source, decided 15 December 2026), which makes all of this free: team names only, nothing personal.
- **Paper:** hat cards (product, developer, tester), three amigos cards for each change, test checklists, prompt notebooks.
- **Kuro's clips** of KTBT and WAISAD: they run their AIs on a gaming PC, so they won't run on club laptops. Techno:bit's tracker runs in the browser, so it's shown live.

No installs: VS Code, Docker and the rest of the developer tools in [IDEAS.md](../IDEAS.md#vibe-coding-and-proper-development) are for later, or an assistant demo.

## Safeguarding (to check before anything's planned)
- **Ages:** Claude is 18+, GitHub 13+. In class, adult assistants drive them, so no student needs an account. At home, an adult holds the AI subscription and types; students 13 and over can have their own GitHub account. All explained to families in [families.md](families.md), which the Club Manager shares before they sign up.
- **No real names** in branch names, commits, pull requests, usernames in the club's repo, or the published game: team names only.
- **Nothing personal goes into an AI:** taught in week 1.
- **The AI writes the game,** so an adult reads every change before it's merged and published. The game's on the real internet, where anyone can see it.
- **Strangers can comment:** in a public repo anyone can open issues, comment and send pull requests, which students will see. Turn on GitHub's interaction limits (only the class's accounts can comment) during the course, and the teacher keeps an eye on it.
- **The examples:** KTBT is set in a bar (drinking, grown-up talk, and words an AI made up live). Pick the clips carefully and watch them all the way through first.
