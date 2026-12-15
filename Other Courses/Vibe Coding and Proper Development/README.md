# Vibe Coding and Proper Development

> **A sketch, not a course yet.** The six weeks are in the [course sketch](course_sketch.md). Nothing gets written for students (handouts, short links) until the open questions in [PLAN.md](../../PLAN.md#vibe-coding-and-proper-development) are settled: safeguarding sign-off, enough adult assistants, and a timed dry run at home.

**The AI writes the code, so we get to spend the course on everything else that makes software useful.**

Everyone's talking about AI writing code. This course shows students how to use it well, and how to **stay in charge of it**: knowing what to ask for, reading what comes back, and spotting when it's wrong. And it teaches what real developers do that isn't typing code, the things that keep a project working when the code arrives fast: the three amigos, version control with Gitflow, pull requests and review, automated tests, documents and open source. A whole class vibe codes one shared game to learn them.

## What one person can vibe code
All made by Kuro, who runs this club, in his spare time, with an AI writing most of the code:
- **[Techno:bit](https://github.com/mtg101/Techno-bit):** the [tracker](https://mtg101.github.io/Techno-bit/tracker/) our micro:bit students make techno tracks with, and the MicroPython player that plays them.
- **[KTBT: Korean Tent Bar Tropes](https://github.com/mtg101/KTBT):** a game made in a week off work, where AIs on his own PC invent, voice and draw every character.
- **[WAISAD: When All Is Said and Done](https://github.com/mtg101/WAISAD):** an experiment. Describe a journey and a 3D world builds itself round the next corner.

## Why "proper development"?
- **Not slop:** AI can churn out rubbish fast. Used well, it lets people make useful things they never could before. The difference is the person: their purpose, their judgement and their checking. An AI is a tool, like a knife: what it does depends on the intent of whoever's holding it. The AI even helps write its own rules for our game, and the class decides them ([more](course_sketch.md#slop-or-not)). And the fair view: the real worries about AI (energy, whose work it learned from, jobs, mistakes, privacy, cost), discussed openly ([more](course_sketch.md#the-fair-view-real-worries-about-ai)).
- **Vibe coding is the next step up,** like C after assembly language and Java after C: you work at a higher level and trust the layers below. But each step left the hard part in place, and this one does too: making it right, testing it, documenting it, and changing it without breaking it are still your job ([more](course_sketch.md#the-next-step-up)).
- **The three amigos:** good software needs product, developer and tester thinking, and when you vibe code you're all three ([more](course_sketch.md#the-three-amigos)).
- **Asking good questions:** there is such a thing as a bad question ("can you make it nicer?"), and vibe coding shows it beautifully: the AI answers instantly and confidently. Vague questions, the X/Y problem, and when showing your best attempt beats asking ([more](course_sketch.md#asking-good-questions)). And bug reports that actually get bugs fixed, unlike most of the ones professionals send each other ([more](course_sketch.md#bug-reports-that-get-bugs-fixed)).
- **Let the computer do the checking:** tests on every pull request, a game that publishes itself, documents that write themselves ([more](course_sketch.md#let-the-computer-do-the-checking)).
- **Open source, done safely:** the game is public; licences, attribution, and what never goes in a public project ([more](course_sketch.md#open-source-all-the-way-through)).
- **A web app, live for anyone:** whatever the class makes is published on GitHub Pages from the same repo, so it's a web app with GitHub Pages' limits (no server, no database, no secrets), and anyone on the internet can watch it being made. The class discusses what that means as a group: another real-world reality of making software ([more](course_sketch.md#where-it-lives-a-web-app-on-github-pages-open-to-everyone)).

## Who it's for, and what it costs
**Ages:** 11+. Good after Scratch, or after any of the micro:bit courses. No typing of code needed (though students who can will want to).

**Students work on the game at home between classes,** so each one needs:
- **the club's usual course fee;**
- **an adult at home with an AI coding agent for two months:** we recommend **Claude Pro, about £18 a month, so about £36** (checked December 2026). Claude is 18+, so the adult types and the student decides. Other coding agents are available: a free chatbot won't do. If the cost is hard, the Club Manager helps, privately;
- **a GitHub account** (free, 13+: under 13s use the adult's);
- **something to work on:** a computer is easiest, a tablet does a lot, a phone some, and libraries have computers.

All of it, for families: [families.md](families.md) (the costs, the accounts, [getting set up](families.md#getting-set-up-about-15-minutes-before-the-first-class) with GitHub and Claude Code, exactly how we use AI, and why different AIs do different jobs).

## How it works
- **One shared game for the whole class,** in a public repo, run with **Gitflow:** each team's change on a feature branch, a pull request into `develop`, and a release into `main` (the version families play) at the end of each class.
- **Teams of three, one hat each** (product, developer, tester), swapping with every change.
- **Adult assistants drive the AI in class;** students decide, read, test and review. Teenage assistants join in as part of the class, and learn too.
- **Every change is checked twice:** by GitHub's automated tests, then by people. Only the teacher merges, and only on a green tick.
- **Our usual class shape:** something working in the first 10 minutes, a short **Today** list, and **More** for anyone who finishes. Every week starts from the merged game, so nobody's stuck behind.

The details: [course_sketch.md](course_sketch.md). The bank of ideas it draws on (tips for using AI well, examples, developer tools): [IDEAS.md](../IDEAS.md#vibe-coding-and-proper-development).

## The six weeks (sketch)
1. **Wish it into existence:** the AI builds a simple game on the big screen. Meet the three amigos. Our first save, and the first release.
2. **Read the code, then change it:** the developer's week. Gitflow, feature branches, pull requests, reading a diff.
3. **The AI is wrong sometimes:** the tester's week. Bug reports that get bugs fixed, then automated tests that GitHub runs on every pull request.
4. **Say exactly what you mean:** the product person's week. Asking good questions, tickets that say what "done" means, and borrowing properly (licences and credits).
5. **Clashes:** merge conflicts, why small branches clash less, and staying safe in public (cheating, secrets, strangers' changes).
6. **Ship it:** release v1.0 the Gitflow way. The game publishes itself and its documents, for families to play at pickup.

## Why it fits us
Fast feedback is built in (a working game in 10 minutes), mixed abilities are fine (some teams make one change, others five, others change the code by hand), and it tackles "following instructions vs understanding" head on: with an AI, following instructions isn't the skill any more. Checking is.
