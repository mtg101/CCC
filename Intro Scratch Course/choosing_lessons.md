# Intro Scratch Course: Choosing Lessons
Why the lessons in the [library](library.md) were picked, and how to judge a new one if you want to pick your own. It all comes from the [2026 learnings](../Scratch%202026-11/learnings.md).

Back to: [Lesson library](library.md) · [Teacher's guide](teacher_guide.md) · [README](README.md)

## Must have
A tutorial goes in the library only if it has all of these:
- **Fast feedback:** something visibly works within the first few steps (about 5 minutes). No 20 minutes of setting up before anything happens.
- **Fits in an hour:** most students can reach the goal in about 40 minutes, leaving time for late arrivals and showing their family at the end.
- **Standalone:** doesn't need last week's project, an earlier tutorial in a series, or a Scratch account.
- **Room to change it:** there are numbers and blocks students can change to make it do something different, not just swap the pictures and sounds.
- **More for those who want it:** we can think of Change it questions, Stretch goals and a Too easy? version.
- **Runs on the club laptops:** in the browser, with no installs and no extra kit (webcam, micro:bit, etc.) unless we've planned for it.
- **Still online:** links move. Each lesson says when it was last checked.

## Good signs
> ⭐ **Strongly preferred: instructions and Scratch on one screen.**
> - **What it is:** Raspberry Pi's newer projects (their names start with `editor-`) open in their own built-in Scratch editor, with the instructions alongside and the starter project already loaded.
> - **Why it matters:** on the club laptops, tabbing back and forth between the instructions and Scratch is a real pain for students.
> - **Example:** [Boat Race, new style](https://projects.raspberrypi.org/en/projects/editor-boat-race). Compare the [old style](https://projects.raspberrypi.org/en/projects/boat-race), with the instructions on their own page and Scratch in another tab (it's gone from Raspberry Pi's project list, so that link may stop working).
> - **Pick these** over the older style whenever there's a choice.

Other good signs:
- **One new idea**, and it's obvious which one (see [the ideas a course covers](library.md#the-ideas-a-course-covers)).
- **Short, clear steps** a beginner can read, with pictures of the blocks.
- **A theme lots of students will enjoy** (games, music, animals, space, sport), not just one group.
- **Something to show their family** at the end.

## Warning signs
Why some tutorials don't make it:
- **Lots of setup before anything moves:** drawing backgrounds, centring sprites, copying scripts between sprites, broadcasts that only pay off later. This is the "keep following the instructions, you'll see later..." problem we had with the jumping game in [our first course](../Scratch%202026-11/learnings.md) and with Nature Rover.
- **Part of a series** that relies on the previous project.
- **Mostly drawing or picking costumes**, with not much code.
- **Needs an account** to save partway through.

## Gotchas: looks simple, isn't
Some projects sound easy ("walk through a forest") but need something Scratch can't do simply, so they turn into lots of fiddly, easy-to-get-wrong steps before the student sees anything. Watch for these when you check a tutorial:
- **Scrolling backgrounds.** The classic. In Scratch, backdrops can't move. So to scroll you have to:
  1. make a backdrop and edit it;
  2. copy it and paste it into a new **sprite**;
  3. make the main sprite **broadcast** "left" and "right" when keys are pressed;
  4. make the background sprite receive those messages and work out how far to move;
  5. do more maths so it **wraps round** when it reaches the edge.

  That's a lot of steps, any of which can go wrong, before anything scrolls.
- **Jumping and gravity.** Getting a sprite to jump and land needs centring sprites, broadcasts and a fair bit of setup first. In our first course, even the best students only got as far as a basic jump.

A tutorial with a gotcha can still work if the **starter project already has the tricky bit built in**, so students start from the fun part. You can make one yourself (see [Starter projects](starter_projects.md)). Otherwise, leave it out, or keep it for an advanced class.

Found another one? Add it here.

## Checking a candidate
When you try a tutorial, write down:
- **Minutes until something works** (time yourself from a blank screen).
- **The one new idea** it brings, from [the ideas table](library.md#the-ideas-a-course-covers).
- **Any warning signs or gotchas.**
- **Any essential instructions hidden behind a "+"**, and any mistakes in the tutorial itself.
- **One Change it, one Stretch and one Too easy?** idea. If you can't think of these, it probably isn't a good lesson for us.

If it passes, write it up in [the library](library.md#the-lessons) and add it to both tables there. If it doesn't, add it to [Checked, not in the library](library.md#checked-not-in-the-library) with the reason, so nobody checks it again.
