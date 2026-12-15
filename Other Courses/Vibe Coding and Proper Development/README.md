# Vibe Coding and Proper Development

> **A sketch, not a course yet.** There's a [course sketch](course_sketch.md) with the six weeks. Nothing gets written for students (handouts, short links) until the open questions are settled: age limits, accounts, safeguarding, and a timed dry run at home. They're listed in [PLAN.md](../../PLAN.md#vibe-coding-and-proper-development).

Everyone's talking about AI writing code. This course shows students how to use it well, and how to **stay in charge of it**. It's the same lesson as Scratch: you are in control, and the code is how you make the computer do what you want. The AI just means the code shows up faster, so the skills become knowing what to ask for, reading what comes back, and spotting when it's wrong.

## What one person can vibe code
Vibe coding is powerful. These were all made by one person (Kuro, who runs this club) in his spare time, with an AI writing most of the code:
- **[Techno:bit](https://github.com/mtg101/Techno-bit):** the [tracker](https://mtg101.github.io/Techno-bit/tracker/) web page that students in our micro:bit course use to make techno tracks, and the MicroPython player that plays them on a micro:bit, drums, bass and tune all at once.
- **[KTBT: Korean Tent Bar Tropes](https://github.com/mtg101/KTBT):** a game made in a week off work. You're the TV producer filming a night in a Korean street bar, and AIs running on his own PC invent, voice and draw every character.
- **[WAISAD: When All Is Said and Done](https://github.com/mtg101/WAISAD):** an experiment. You describe a journey ("the road winds down to a river") and a 3D world builds itself round the next corner.

## The next step up
Vibe coding feels like the next natural step in programming, not something completely new. Every step so far has let programmers work at a higher level and trust the layers underneath:
- In **assembly language** you tell the chip exactly what to do, one instruction at a time.
- In **C** you write `if`, `else` and loops, and trust the compiler to turn them into the chip's machine code.
- In **Java** most programmers never look at the bytecode their code becomes. They don't think about how that runs on the operating system, perhaps inside a Docker container, on a virtual machine, on a real chip that breaks each instruction into even smaller steps (microcode) before it runs.
- **Vibe coding** moves up one more level: you say what you want, and trust the AI to write the code.

## But you still have to know how to develop
Each step made the easy part easier, and the hard part stayed:
- **Assembly language** is easy until it has to run fast.
- **C** is fine until you have to manage the memory yourself.
- **Java** looks after the memory, but your program still has to cope when thousands of people use it at once.
- **Vibe coding** is the same. Getting something to work once is easy. Making it right, testing it, making it cope with lots of users, documenting it, and changing it without breaking what worked yesterday are still your job. You need to know how to do that, or at least how to ask the AI to do it properly.

So this course is about both: the AI, and the habits real developers use that aren't typing code. Those are saving versions, checking changes, testing, and working on one project with other people without wrecking it. Scratch and MakeCode never need them. A whole class vibe coding one game does.

## Who it's for, and where it fits
**Ages:** 11+. Good after Scratch, or after any of the micro:bit courses. No typing of code needed (though students who can will want to).

## How it works
- **One shared game for the whole class,** vibe coded together over the six weeks. That's what makes branches, pull requests, review and clashes real, not made-up exercises. It's how real open-source projects work.
- **Adults drive the AI.** In class, an assistant at each table types what the students ask for, so students under 13 don't need AI or GitHub accounts. Students decide, read, test and review.
- **Every change is small,** made on its own branch, and checked before it goes in. **Only the teacher merges,** so nobody breaks the class game by accident.
- **Every week starts from the game as it was merged,** so students who missed a week or arrive late can join straight in.
- **The same class shape as our other courses:** something working in the first 10 minutes, a short **Today** list, and **More** for anyone who finishes.

## The six weeks (sketch)
1. **Wish it into existence:** pick a simple game and watch the AI build it on the big screen. Our first save.
2. **Read the code, then change it:** change a number by hand, then each pair's first change on its own branch. Reading a diff.
3. **The AI is wrong sometimes:** the tester's week. Bugs, good bug reports, and a test checklist.
4. **Say exactly what you mean:** the product person's week. Clear requests, and a to-do board of tickets.
5. **Clashes:** two changes to the same thing. Sorting out a merge conflict, and the developer's questions (how could someone cheat?).
6. **Publish it:** the game goes on the real internet, for families to play at pickup. Then a look back through the history.

The details, the tips each week teaches, and what we'd need: [course_sketch.md](course_sketch.md). The original idea, with the bank of tips for using AI well, the "three amigos", examples to show, and a list of developer tools, is in [IDEAS.md](../IDEAS.md#vibe-coding-and-proper-development).

## Why it fits us
Fast feedback is built in (a working game in 10 minutes), mixed abilities are fine (some pairs ask for one change, others for five, others change the code by hand), and it tackles "following instructions vs understanding" head on: with an AI, following instructions isn't the skill any more. Checking is.
