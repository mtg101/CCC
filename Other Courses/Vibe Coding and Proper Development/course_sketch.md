# Vibe Coding and Proper Development: a course sketch
A first sketch of the six weeks, and the thinking behind them. In one line: **the AI writes the code, so we get to spend the course on everything else that makes software useful.** Not a course yet: no handouts or short links until the open questions in [PLAN.md](../../PLAN.md#vibe-coding-and-proper-development) are settled. Back to the [README](README.md) · For families: [families.md](families.md) · The bank of tips, examples and tools it draws on: [IDEAS.md](../IDEAS.md#vibe-coding-and-proper-development).

## Slop or not
**AI can make slop.** An offensive meme in seconds, a terrible sign for the new chicken shop, endless AI-made tunes filling music apps. Fast, cheap, and nobody cared whether it was any good. Students have seen plenty of it, and some will think that's all AI is.

**Used well, it's really powerful.** Much of the difference is the person using it: what they're trying to make, and whether they check it.
- **It lets people with little time make useful things.** This club's courses were planned with an AI: volunteers with a few spare hours have built fully documented, tested courses, with guides, handouts, pictures and checks that run by themselves, that no volunteer could have written alone ([the story](../IDEAS.md#vibe-coding-and-proper-development)).
- **It lets you go where you couldn't before.** You can vibe code a map that shows your town's bus stops or the weather, without knowing how map drawing works inside. Kuro doesn't know how the [Techno:bit tracker](https://mtg101.github.io/Techno-bit/tracker/) works beyond the big idea, but it lets creative students make their own tunes and play them on cheap gadgets. We'd rather students made their own music than listened to slop (that's our opinion, and you're welcome to argue with it).
- **And that's exactly when the habits matter.** If you can't read every line, the tests, the checks and the people reviewing it are how you know it works. That's what this course teaches.

So the question for any AI-made thing, including ours: did a person decide it was worth making, make it for someone, and check it's right? Then it isn't slop.

**It comes down to intent: an AI is a tool, like a knife.** A kitchen knife makes dinner, or hurts someone: the knife doesn't decide, the person holding it does. If you mean your AI project to be good, you can make it good. If someone means harm, the AI makes them faster at that too. But it's not *only* the user: unlike a knife, an AI comes with choices already made by the company that built it (what it learned from, what it refuses to do, what it costs), and those matter too. And rules don't save you on their own.

**Asimov's Three Laws of Robotics,** from Isaac Asimov's robot stories (first all together in "Runaround", 1942, and collected in *I, Robot*, 1950):
1. A robot may not injure a human being or, through inaction, allow a human being to come to harm.
2. A robot must obey the orders given it by human beings, except where such orders would conflict with the First Law.
3. A robot must protect its own existence, as long as such protection does not conflict with the First or Second Law.

They sound watertight. **The point of the stories is that they aren't:** almost every one is about the laws going wrong. In "Runaround" a robot gets stuck running in circles, caught exactly between an order (Law 2) and danger to itself (Law 3). Robots follow the words of a rule rather than what was meant, find loopholes nobody spotted, or meet a situation the rule-writer never imagined. And laws written by someone with bad intent would be a very different story again.

That's why those stories are so good. As the saying goes, **"a good science fiction story should be able to predict not the automobile but the traffic jam."** Anyone can imagine cars in the future; the clever bit is imagining what goes wrong when everyone has one. The line is usually credited to the science fiction writer and editor **Frederik Pohl**, though in his 1968 editorial for *Galaxy* magazine he passed it on from someone else, possibly Asimov himself ([where it came from](https://quoteinvestigator.com/2019/10/23/traffic/)).

It's the same with our AI's rules (below): it will follow the words, miss the meaning, and find the gaps. That isn't a reason not to write rules: it's why we also have tests, reviews and a person deciding.

**You can even get the AI to help write its own rules.** Coding agents read a rules file in the project (for Claude Code, a `CLAUDE.md`) every time they start: how this project works, and what never to do. Ask the AI to draft its own rules for working on our game, then the class reads them, argues, and changes them, because the people are in charge of the rules, not the AI. Ours would say things like: nothing personal ever goes in; only change what the ticket asks; a test with every change; explain what you changed. The AI then follows them every time, in class and at home. (This club's repo has one too, partly written by its AI.)

## The fair view: real worries about AI
This course is enthusiastic about AI, so it owes students the other side too. These are real concerns, held by thoughtful people, and some families will share them. We put them on the table and discuss them; nobody is told what to think.
- **Energy and water:** the big AIs run in data centres that use a lot of electricity and water.
- **Whose work it learned from:** AIs learned from huge amounts of writing, code, art and music, mostly without asking or crediting the people who made it. That sits awkwardly next to our own lessons on licences and attribution, and we say so.
- **Jobs and skills:** some people worry it'll take jobs, or that people (students included) will stop learning to do things themselves. It's why this course has students read code, change it by hand, and check everything.
- **It can be confidently wrong, and biased:** it makes things up, and can repeat unfair ideas from what it learned.
- **Privacy:** what you type goes to the company that runs it.
- **Cost and access:** the best tools cost money. This course needs about £36 of AI per family, which not every family can find. (We help any family who asks, privately: see [families.md](families.md).)
- **A few big companies** run the most capable AIs, and decide how they work and what they cost.

Some people weigh all this up and decide not to use AI, or to use it as little as possible. That's a reasonable view. This course's view is that it's here, it's powerful, and the best thing we can do is teach students to use it well, check it, and think for themselves about when to use it at all.

## The next step up
Kuro's view (and plenty of developers share it) is that vibe coding is the next natural step in programming, not something completely new. Every step so far has let programmers work at a higher level and trust the layers underneath:
- In **assembly language** you tell the chip exactly what to do, one instruction at a time.
- In **C** you write `if`, `else` and loops, and trust the compiler to turn them into the chip's machine code.
- In **Java** most programmers never look at the bytecode their code becomes. They don't think about how that runs on the operating system, perhaps inside a Docker container, on a virtual machine, on a real chip that breaks each instruction into even smaller steps (microcode) before it runs.
- **Vibe coding** moves up one more level: you say what you want, and trust the AI to write the code.

**The honest difference:** a compiler is predictable. The same code gives the same result every time, and compilers have been tested for decades. An AI isn't: the same request can give different code each time, and it can be confidently wrong. So this step comes with less reason to trust the layer underneath, and some experienced developers think vibe coding just produces code nobody understands. They have a point. That's exactly why the rest of this course exists.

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

## Asking good questions
**There is such a thing as a bad question.** (In class, though, every question is welcome: asking is how you learn, a vague question is just a first draft, and we improve it together. Nobody ever gets laughed at for asking.) A slightly controversial opinion, but anyone who's worked on real software has seen it: a team spends six months building exactly what was asked for, and it turns out not to be what anyone needed. It isn't special to AI, but vibe coding shows it beautifully, because an AI answers a bad question instantly and confidently, and you get a bad result in seconds instead of months.

*"I don't like the UI you made. Can you make it nicer?"* is a bad question. What's wrong with it? Nicer how? What should stay? The AI can only guess, and it will.

**Three ways questions go wrong:**
- **Too vague:** "make it nicer", "make it more fun", "it's broken". Nobody knows what you mean until you say. Better: *"The buttons are hard to read on a phone. Make the text bigger and darker. Leave the layout alone."* Or, if you don't know yet what you want: *"Give me three different looks, so I can pick one."*
- **The X/Y problem:** you want X, you've decided Y is the way to get it, and you ask about Y. *"How do I make the score go down by 1 after it goes up by 2?"* (Y), when the real problem is *"the score goes up twice when I click"* (X). You get a good answer to the wrong question, and a patch on top of a bug. In real teams this is how months get wasted: a customer asks for a feature (Y) when what they need is a problem solved (X). Ask about the problem, not your fix.
- **Leading:** *"Is this a bug?"* gets a yes from an AI, which likes to agree. *"What's wrong with this?"* gets something useful.

**Sometimes the best question isn't a question.** Cunningham's law: *the best way to get the right answer on the internet is not to ask a question, it's to post the wrong answer*, because people can't resist correcting it. Something like it works with AI and people alike: show your best attempt (a draft ticket, your guess at the cause, your plan) and ask what's wrong with it. You get a sharper answer than from a blank "how do I...?". With an AI, ask it outright to find the problems: it won't argue unless you ask.

**A good question has:** the context (what this is, what you're using), the goal (the X, not your Y), what you tried and what happened against what you expected, what not to touch, and how you'll know it's done. The three amigos' card is a good question, written down.

It's the same with people: a good bug report (week 3) and a good ticket (week 4) are good questions. And when a student asks an assistant for help, the assistant can ask back: "what did you expect to happen, and what happened instead?" More ways in: [IDEAS.md](../IDEAS.md#vibe-coding-and-proper-development) ("the art of asking what to ask", and "make it more fun doesn't work").

## Bug reports that get bugs fixed
**Questions can be bad, and bug reports very often are.** Here's one that reaches real professionals at work, more often than you'd believe:

> *"I got an error while I was doing something. Can't remember when, or what it said. FIX IT NOW!!!"*

Nobody can fix that. They can't make it happen again, so they can't see it, so they can't tell when it's fixed. (To be fair to whoever sent it: they were probably stressed, and nobody ever taught them what a useful report looks like. Be kind to the person, and clear about what the report needs.) The next generation can do better, and an AI is the perfect practice partner: give it a report like that and watch it guess wrong.

**A bug report that gets the bug fixed says:**
- **What you did:** the steps, in order, so someone else can make it happen again (*"open the game, click start, click the target twice quickly"*). If you can't make it happen again yourself, say so: that's useful too.
- **What you expected:** *"the score goes up by 2"*.
- **What actually happened:** *"the score goes up by 4"*. Not "it's broken".
- **The exact error,** copied or screenshotted, never remembered: *"something about undefined"* wastes everyone's time. The browser's developer tools (F12, week 2) show the real message in the console.
- **Where and when:** which version (the release, v0.3), which device and browser (a phone? which one?), and roughly when.
- **How often:** every time, sometimes, or once.
- **One bug per report,** and a title that says what's wrong (*"Score goes up twice on a quick double click"*, not *"BUG!!!"*). Check it isn't reported already.
- **Calm:** how bad is it (can't play at all, or a wrong colour)? Shouting doesn't make it faster; a good report does.

The same report works for a person, a GitHub issue, or the AI: paste it in, and the AI's first answer is far better. And GitHub can help: a **bug report form** for the repo's issues (written with the AI in week 3) asks for each of these, so nobody can forget them.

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
- **Week 4: licences and attribution.** "Public" doesn't mean "free to take": a licence says what others may do. **Permissive** ones like MIT (do anything, just keep the credit, even lock it up in your own closed product) against **copyleft** ones like the GPL and Creative Commons ShareAlike (do anything, but what you make from it must stay just as open; the club's own [licences](../../README.md#licence-open-source-and-copyleft) are copyleft). Both are fair choices, and so is closed source: lots of people earn their living from software they sell. The class picks the game's licence. Borrow a picture or sound from a free library: read its licence, and credit it on the game's credits page. And when there's no licence, only a friendly "yes, go ahead": that's permission, not a licence, so say exactly what was agreed and no more, credit them, and ask them to put it in writing (the club's own example: [Tom's skill](../../README.md#licence-open-source-and-copyleft)).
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

**What we could do instead:** keep the game on GitHub Pages and add a separate backend service it calls, like Supabase for a shared high-score table. That brings its own lessons: keys in public code, locking the data down, and strangers being able to send things to the club's game, not just see it. Options, free plans and rules: [backends.md](backends.md). Decided 21 December 2026: not in this course. In class, "a world high-score table" stays a ticket that hits the wall, and why; a backend is the start of a later course.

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
  - **Why Gitflow, to be fair:** it makes every step visible (branches, releases, hotfixes), which is great for learning. Many teams now use something simpler, like trunk-based development, and Gitflow's own inventor, Vincent Driessen, has since suggested simpler workflows for web apps that are released all the time. Week 5 compares the two.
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
- **The AI's rules file** (`CLAUDE.md`) lives in the repo, drafted by the AI and decided by the class: nothing personal, only change what the ticket asks, a test with every change. The class adds a rule whenever the AI gets something wrong twice, through a pull request like any other change.
- **A prompt notebook** all course: every request that worked well gets written down. Students leave with their notebook and a game on the internet.

## The six weeks (a sketch)
Each week: a **Start here** that has something working in the first 10 minutes, a **Today** list of 3 or 4 steps (a good hour), and **More** for anyone who finishes.

| Week | Title | Hat in focus | Start here | Today | More | Developer habit | AI tips |
|---|---|---|---|---|---|---|---|
| 1 | **Wish it into existence** | Meet the three amigos | As students arrive, a 5-minute show of what one person can vibe code: Techno:bit's tracker live, KTBT and WAISAD as short clips. Then the class picks a simple game (click the target, get a point) and the teacher asks the AI for it on the big screen | 1. Play it. 2. Meet the three hats: each team makes one tiny change (a colour, a sound, a speed). 3. Save it: a commit, and the history. The teacher releases v0.1: it's live at a link. 4. It's live and open source: anyone on the internet can see the game and its code as it's made. As a group: what does that mean, and what should never go in? ([where it lives](#where-it-lives-a-web-app-on-github-pages-open-to-everyone)) | Different AIs do different jobs ([families.md](families.md#different-ais-do-different-jobs)): KTBT uses three. What did the person do, and what did the AI do? | **Commits and the history**; `main` and `develop` set up. Before class, the teacher has the AI draft its own rules file (`CLAUDE.md`); the class checks it ([why](#slop-or-not)) | Never paste passwords, addresses or anyone's details into an AI. Context first |
| 2 | **Read the code, then change it** | Developer | Find the number that sets the speed, change it by hand, see what happens | 1. The Gitflow picture on the board. 2. Each team's first change on its feature branch: the developer explains it to the team before it's asked for. 3. A pull request into `develop`: read the diff, what exactly changed? Review kindly. 4. Peek inside the game with the browser's developer tools (F12) | Change something by hand, with no AI | **Gitflow: feature branches, diffs and pull requests**; release v0.2 | "Explain the bit that moves the target." Say what not to touch |
| 3 | **The AI is wrong sometimes** | Tester | Ask for something tricky, and spot what's broken | 1. **Bug reports that get bugs fixed:** the teacher reads out a terrible one ("I got an error, can't remember what, FIX IT NOW"); the class pulls it apart, then each team writes a [good one](#bug-reports-that-get-bugs-fixed) for the bug it found: steps, expected, what happened, the exact error from F12, which version and device. 2. Write the game's test checklist. 3. On the big screen, the AI turns the checklist into **automated tests** and a **GitHub workflow** that runs them on every pull request. Break the game on purpose: red cross. Fix it: green tick. 4. From now on each team's tester adds a test with every change | Ask the AI to write the repo's **bug report form** (a GitHub issue form with those fields). Make a bug on purpose: do the tests catch it? If not, write the test that would | **Automated tests on every pull request** (continuous integration): no green tick, no merge | It wants to agree with you. "How sure are you?" Work out the cause before fixing. Go back to the last save that worked |
| 4 | **Say exactly what you mean** | Product | One student writes instructions for a drawing, another draws exactly what's written. Hilarity | 1. Turn the class's ideas and bugs into tickets (GitHub issues) with what, why, and **"done means..."**: the tester's checks, written first, which become the tests. Some won't fit GitHub Pages (a world high-score table): why not, and what could we do instead? Watch for the [X/Y problem](#asking-good-questions): is this ticket the problem, or someone's fix for it? 2. Each team picks a ticket and holds its three amigos meeting. 3. Borrow a picture or sound from a free library: read its licence, credit it. 4. The class picks the game's own licence | Write a CONTRIBUTING guide (how to send a change, on one page) with the AI | **Tickets, specs and checks written first; licences and attribution** | There are bad questions: "make it nicer" and the X/Y problem. Cunningham's law: show your draft and ask what's wrong with it. Ask the AI what to ask |
| 5 | **Clashes** | Developer | Two teams change the same line, on purpose | 1. Sort the merge conflict out on the big screen: update the feature branch from `develop`, fix the clash there, and the tests catch what it broke. 2. Why long-lived branches clash more, and small pull requests merged often clash less (the idea behind trunk-based development, the other way teams work). 3. The developer's questions: how could someone cheat at our game? Each answer becomes a ticket and a test. 4. Safe in public: secrets, and strangers' pull requests | What if it crashes? Ask the AI to add logging | **Merge conflicts**; keeping feature branches small and up to date | Ask for options, not an answer. "How could someone cheat at this?" |
| 6 | **Ship it** | All three | The game's documents page and release notes are already set up (the assistants add those workflows before class). On the big screen, the AI writes the last one: **publish the game by itself** whenever a release is merged into `main` and the tests pass | 1. Last tickets from the board: each team's pull request adds its part to the README (how to play, how it works). 2. **Release v1.0** the Gitflow way: a release branch, last checks, merge into `main`, tag it. Watch it publish, with its documents page and release notes. 3. Open it on a phone. A bug in the live game? A **hotfix**. 4. Look back through the history: who added what, what broke, how the tests caught it. Then, as a group: is our game [slop](#slop-or-not)? Was the AI worth it, given the [worries](#the-fair-view-real-worries-about-ai)? Everyone's answer is allowed | How this club's own courses were made with an AI ([the story](../IDEAS.md#vibe-coding-and-proper-development)) | **Releases, hotfixes, automatic publishing and documents** | Keep your prompt notebook. Fresh chat with a summary |

Students show their families the game at pickup, from the link.

**The fallback:** if the AI's workflow doesn't work first time on the big screen (it might not: good lesson), the assistants have a working one ready on a branch, tried in the dry run.

**More, any week:** ask the AI to explain a line you don't understand; write the test first, then get the AI to make it pass; make it work on a phone (and test it on a phone-sized screen); ask the AI to write a check that nags about messy code (a linter) and add it to the workflow; get the AI to build you a tool (a page of sliders to try jump heights before changing the game).

## What we'd need
Rough, to cost properly in a BOM if the course goes ahead:
- **Laptops with a browser** (the club's), and the big screen.
- **Claude Code (on Claude Pro)** for the teacher and each adult assistant driving it in class. Each adult uses their own (decided 21 December 2026): not a club cost.
- **For each student, at home** (paid by families, on top of the course fee): an adult with an AI coding agent for two months (Claude Pro, about £36, checked December 2026) and a GitHub account (free), on a computer, tablet or library computer (the club can't lend them). All set out in [families.md](families.md).
- **Help with the AI cost** for any family who asks: a small pot (from Kuro or the club), handled privately by the Club Manager, so nobody else knows who had help.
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
