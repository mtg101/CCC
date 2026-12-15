# Vibe Coding and Proper Development: a course sketch
A first sketch of the six weeks. Not a course yet: no handouts or short links until the open questions in [PLAN.md](../../PLAN.md#vibe-coding-and-proper-development) are settled. Back to the [README](README.md) · The idea it grew from, and the full bank of tips and tools: [IDEAS.md](../IDEAS.md#vibe-coding-and-proper-development).

## The big idea
When you vibe code, you're the whole team. In real teams, three people talk a feature through before anyone builds it (the [three amigos](../IDEAS.md#vibe-coding-and-proper-development)):
- **Product:** *what* should it do, and why?
- **Developer:** *how* will we build it, and what could go wrong with it (cheating, crashes, going back)?
- **Tester:** *how will we know it works?*

The AI can type the code, but those three jobs are still the student's. Each week practises one of them, and adds one real developer habit that the AI makes necessary.

## How it would run
- **One shared game,** in one GitHub repo for the class, owned by the club (not anyone's own account). A single web page (one HTML file, a few hundred lines), so every AI change comes back in a minute or two.
- **Pairs, one change each.** Each pair picks one small change, the assistant at their table asks the AI for it on a branch named after the pair's team name (never real names), and the pair checks it against their own test list before it becomes a pull request.
- **Adults drive the AI and GitHub in class:** one assistant per table (2 or 3 pairs), so nobody queues for one screen. Students under 13 can't have their own accounts, and this way they don't need them.
- **Review on the big screen:** the teacher shows a few pull requests: read the diff, try it, "does it do what it says? Did it break anything?" Assistants review the rest at the tables. "Not yet, because..." is a fine answer, and the pair says what they'll change. This is checking the class game, not show and tell: everyone's change is part of the same game.
- **Only the teacher merges.** GitHub's branch protection enforces it.
- **Every week starts from the merged game,** so a pair's broken week 2 never stops their week 3.
- **Between classes (optional, 13+ with their family's OK):** students can vibe code their own additions at home on their own branch, for review next week. The class has to work for students who did nothing at home.
- **The two-minute rule:** if one AI change takes more than about two minutes, the game is too big or the tool is too slow for class. While the AI works, the pair writes down what they expect to change, and writes their next request.
- **A prompt notebook** all course: every request that worked well gets written down. Students leave with their notebook and a game on the internet.

## The six weeks (a sketch)
| Week | Title | Hat | Start here (first 10 minutes) | Today (the core) | Developer habit | AI tips |
|---|---|---|---|---|---|---|
| 1 | **Wish it into existence** | All three | The class picks a simple game (click the target, get a point) and the teacher asks the AI for it on the big screen | Play it. Each pair asks for one tiny change (a colour, a sound, a speed) at their table. What one person can vibe code ([Techno:bit, KTBT, WAISAD](README.md#what-one-person-can-vibe-code)): Techno:bit's tracker live in the browser, the other two as short videos. What did the person do, and what did the AI do? And what does it take to keep them working? | **Commits:** our first save, and the history | Never paste passwords, addresses or anyone's details into an AI. Context first |
| 2 | **Read the code, then change it** | Developer | Find the number that sets the speed, change it by hand, see what happens | Each pair's first change on its own branch, then a pull request. Read the diff: what exactly changed? Peek inside with the browser's developer tools (F12) | **Branches, diffs and pull requests** | "Explain the bit that moves the target." Say what not to touch |
| 3 | **The AI is wrong sometimes** | Tester | Ask for something tricky, and spot what's broken | Describe a bug well ("the score goes up twice when I click", not "it's broken"). Write the game's test checklist, and check every change against it | **Testing:** a pull request that fails the checklist gets "not yet" | It wants to agree with you. "How sure are you?" Work out the cause before fixing. Go back to the last save that worked |
| 4 | **Say exactly what you mean** | Product | One partner writes instructions for a drawing, the other draws exactly what's written. Hilarity | Turn the class's ideas and bugs into tickets on a to-do board, each one clear enough to build. Each pair picks a ticket | **Tickets and specs** | "Make it more fun" doesn't work. Ask the AI what to ask. One thing at a time |
| 5 | **Clashes** | Developer | Two pairs change the same line, on purpose | Sort the merge conflict out together, on the big screen, then in pairs. The developer's questions: how could someone cheat at our game? What if it crashes? | **Merge conflicts**, and small changes merged often | Ask for options, not an answer. "How could someone cheat at this?" |
| 6 | **Publish it** | All three | The game goes live on GitHub Pages: open it on a phone | Last fixes from the board. Write the game's README with the AI's help: how to play it, how it works, and how to add to it. Look back through the history: who added what, what broke, how we fixed it. How this club's own courses were made with an AI ([the story](../IDEAS.md#vibe-coding-and-proper-development)) | **Publishing and documenting**, and the history as the project's story | Keep your prompt notebook. Fresh chat with a summary |

Students show their families the game at pickup, from the link.

**More, for anyone who finishes** (any week): ask the AI to explain a line you don't understand; make a change by hand, with no AI; write the test first, then get the change to pass it; make a bug on purpose and see if your partner can find it from the history; make it work on a phone; get the AI to build you a tool (a page of sliders to try jump heights before changing the game).

## What we'd need
Rough, to cost properly in a BOM if the course goes ahead:
- **Laptops with a browser** (the club's), and the big screen.
- **An AI tool that makes single-page web apps,** fast, on an account for each assistant driving it (likely a paid plan each: to price).
- **A GitHub organisation for the club,** with a private repo per course run, branch protection on, and GitHub Pages for publishing. Free.
- **Paper:** test checklists, the to-do board (sticky notes on a wall work fine), prompt notebooks.
- **Kuro's videos** of KTBT and WAISAD (Techno:bit's tracker runs in the browser, so it's shown live): they run their AIs on a gaming PC, so they won't run on club laptops.

No installs: VS Code, Docker and the rest of the developer tools in [IDEAS.md](../IDEAS.md#vibe-coding-and-proper-development) are for later, or an assistant demo.

## Safeguarding (to check before anything's planned)
- **Ages:** GitHub and most AI tools are 13+ (some 18+). In class, adults drive them. Home use is only for 13+, with their family's OK, asked for by the Club Manager.
- **No real names** in branch names, commits or the published game: team names only.
- **Nothing personal goes into an AI:** taught in week 1.
- **The AI writes the game,** so an adult reads every change before it's merged and published. The game's on the real internet, where anyone can see it.
- **The examples:** KTBT is set in a bar (drinking, grown-up talk, and words an AI made up live). Pick the clips carefully and watch them all the way through first.
