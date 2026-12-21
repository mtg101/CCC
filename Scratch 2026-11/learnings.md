# 2026 Class Learnings
So the new class of 2026 is coming to an end - and by new class I mean all the teachers and assistants!

Despite technical issues with the school WiFi not working until the last few classes of the year (phone and tablet and 5G boxes got us through, despite the classroom being a little Faraday Cagey...), none of the teachers knowing Scratch in any useful way beyond "well I get what an IF block does" (thank the gods for our Duke of Edinburgh assistants who actually know the ins-and-outs of Scratch!), and nobody in thr group having any pedagogic training... 

The kids seem to enjoy it. The parents all say their love the classes. Kids we thought were just going through the motions then want to get Scratch accounts so they can continue at home. Parents are asking us about what sort of laptop to get for their kid so they stop hogging the main family laptop! 

But we know we're not doing the best for all the kids. Some turn up, do the lesson in silence on their own without ever asking a question to talking to anyone else. May as well have done the tutorial at home. Others look at the tutorial and it looks too easy. Other slog through the steps, get things working, but when you ask them "so what could you make it do differently?" only ever talk about different sounds or images - not the code.

We can do better.

So: here's the things I've learned from this year, and ideas how we can improve.

# Observations

## Beginner or Advanced Scratch? Always a Mix
Kids and parents don't really know if they're beginners or advanced. Plus we get some Dunning–Kruger effect where someone who's done a couple of Scratch things at school things they don't need the beginners class, and kids who spend a lot of time on Scratch look at the 3D rendering engines on there and go "I am such a noob!". Add in "we've for swimming class at 10 so... you'll be OK in the advanced class at 11.15" and it's always going to be a mix. 

So we need to structure all classes so it works for all levels. A simple thing everyone can do, but more for those who find that too easy. (This will be a recurring theme.)

## Fast Feedback
Many of the Raspberry Pi courses take a lot of set up before you can see what your code is doing.

The classic is that making a scrolling background requires making a background, then editing ato copy/pasta it into a sprite that you then use broadcasts to... It's a whole bunch of dragging in code blocks to set things up for some future clever result. 

But it results in us just saying "yeah keep following the instructions, and then you'll see later..."

I'm no pedagog but I've heard kids are worse with delayed gratification than us adults so...

**So we need to make sure that all the tutorials we pick are quick to get something the kids can see working.**

I saw this in [Class 4](class_4_handout.md) where you have to mess about centering sprites, broadcasting things, and all sorts before you see your sprite jump. The best students only got as far as basic jumping :(

Even in the advanced class, with kids who should be in the advance class: messing about with all that setup for Nature Rover before you can see you code do anything?

Well the kids plough through it, but it leads to the next problem...

## Understanding What Code Lets Them Do: not just following instructions...
So we get the kids to drag lots of blocks around to eventually get to something working. Lots of the kids can follow instructions for no good reason very well (see Rant below...) but...

But you ask them "so what do you want to make it do now?" and... they don't seem to get that they can change the code to make it do different things. They just followed the instructions, it worked, so they did good. (see Rant below!)

**We need to make sure the kids understand that they are in control, and these blocks are how they make computers do what they want.**

Fast feedback helps here. If you can add just a few blocks and make something happen, we can then say "so how could you change it? Make them move faster? Make them go the other way?" so they understand the code let's them be in charge.

## Tardiness
You aren't going to have the whole class there spot on at 10am. Or by 10.10am...

Can't do much about it: we have to structure classes to work if we have a trickle of students coming in. 

Big 3min speeches to kick of the class don't work. Need to be able to say "hey come on in, grab a seat, here's what we're doing this week" in like 30s.


## Scratch Accounts
Nobody wants them... until they do.

At the beginning of the course most kids don't have them, parents don't get it so even if we email them they don't do it. But then a kids gets it - and they want to continue their project at home.

So we need to plan around this. ANd I think we kinda worked it out:
- beginner classes are a new tutorial each week
  - you only need an account if you want to keep doing it
- advanced class
  - Claude can create us checkpoints for each stage so kids don't have to start afresh each week

## They are all of indeterminate age with families
I don't have kids and I have no idea how old the students, or for that matter the helpers are. I knew this.

But turns out I have no idea about genders either. No complicated 23-gender non-binary trans issues. Just back in my day: short hair boy, long hair girl. I've got genders wrong for 3 kids so far - only once out loud.

**So it's just easier if everyone is they.** Only [redacted]s will object and they can [redacted] themselves. 

Also I found myself stumbling when I say "when your parent**s** pick you up" or "you can show it to your parent**s**". FFS I'm from a single parent family myself. 

**Just say 'your family' rather than stumbling over plural parents.** It works for parent, aunts, grandparents, siblings, guardians...

## micro:bits (Class 5, 12 December): they loved it, and raced through it
We ran [Class 5](class_5_handout.md) twice: once for the beginner Scratch class, once for the further Scratch class.

**The students loved it, and sailed through every tutorial on the page in the hour. Even the beginners.** That's emoji, name badge, buttons and sounds, shake to roll a dice, the light, clap and touch sensors, and radio chat. Those tutorials were meant to fill most of the planned 6-week micro:bit Blocks course: every week's quick win from Week 1 to Week 5. So that course, as planned, was far too slow.

And it wasn't just following steps. Some worked out item 7 (a sound when a radio message arrives) themselves. Some in the beginners class invented their own strange game: cover the light sensor, then shout at it, then it rolls a dice, and if you get a 6 it plays a tune. That's three sensors and an **if**, chained together, made up by beginners in their first hour with a micro:bit.

At the team meeting after class, the idea of moving on to Python sooner (micro:bit Blocks to Python) was really favoured.

**What we changed (12 December 2026):** the Blocks course and Blocks to Python became one course, [micro:bits: Blocks to Python](../Microbit/1%20-%20Microbits%20-%20Blocks%20to%20Python/README.md): three fast weeks of Blocks (much of this taster in Week 1, with more to invent), then three moving to Python. It opens with demos (the Techno:bit band, the OLED and light strips got students excited), and has paired weeks. See [PLAN.md](../PLAN.md#microbit-1-blocks-to-python).

### Downloading just worked
We expected trouble connecting the micro:bits and downloading code to them. There wasn't a single problem, in either class.

The one fix: the handout's download steps need to show the two cases clearly. **The first time**, clicking **Download** makes MakeCode pair with the micro:bit (follow its steps, pick the micro:bit in the browser's list, click **Connect**). **Every time after that**, just click **Download**. Done in every micro:bit course's handouts.

An assistant spotted that "buttons and sounds" (item 3) links to the **Smiley Buttons** tutorial, which has faces but **no sounds**: the sound was a separate step on our handout, easy to miss. Now noted wherever we link Smiley Buttons. When a handout's heading promises something, check the tutorial actually does it.

## The Techno:bit tracker (Class 6, 19 December): great to show, too hard to make music in
[Class 6](class_6_handout.md) played tunes in the [Techno:bit tracker](https://mtg101.github.io/Techno-bit/tracker/) on the micro:bits, alongside a winter Scratch scene.

**The tracker went down well, but making your own music in it was too hard**, even with its **Show me** help. Even the assistants didn't get it, and analogies (an organ grinder's music roll) didn't land. What students **did** get was making a simple melody with MakeCode's **melody** block.

So the tracker is best used as a **show**: blocks can only play one sound at a time, and here's what MicroPython can do (four sounds at once, so one micro:bit plays every part of a song). Making your own music in it is for anyone who wants to try, and needs time at home to get the hang of it. (In the Techno:bit project, Kuro's looking at reusing the melody block's idea: in blocks, one note at a time; in MicroPython, more.)

**The micro:bit is too quiet for a classroom.** In a quiet room at home you can hear it; in a class you have to hold it to your ear. So we borrowed the classroom's wired headphones and put them on crocodile clips (pin 0 to the plug's tip, GND to the part nearest the cable). It worked great, and was a good way to show students that clipping wires onto things just works, and to explain mono and stereo. The headphones are always there to borrow (see [CUPBOARD.md](../CUPBOARD.md#can-borrow-from-the-classroom)).

**The big TV is a touchscreen**, but the touch only works when the laptop's screen is **mirrored** to it, not extended. Now in every teacher's and assistant's guide.


# Changes

## Fast Feedback, Understand It, Get Creative
Beginner in beginner class, advances in beginner, beginner in advanced, advanced in advanced... it works for everyone.



## Class Templates
Doing a whole handout per class... not really worth it.

Basically you just need 6 good tutorials (fast feedback, lots of ways to explore after, etc) and you can run the same system each week. For advanced maybe 2-3 tutorials split over the weeks. But it all works the same way. And there's not point planning a 3min intro if the kids are trickling in...


## Project Groups






# Rant
I saw an Instagram post recently that said something like:

    "Kids are experts at learning, they do it all the time, 
    from walking to talking to playing to exploring... 
    then we send them to school and tell them they aren't doing well 
    because they don't learn the way we try to teach them." 

The joke of course is...

![Principal Skinner from The Simpsons, thinking to himself: "No, it's the children who are wrong."](noits.png)

*Picture: Principal Skinner in The Simpsons, © 20th Television. Quoted here, not covered by this repo's CC BY-SA licence.*

But it's not funny when you see it for yourself. (I don't have kids myself, so this is all new to me starting to help out this year.)

When the smartest kids in the classes we run are all 'struggling at school' according to their parents - I flip between tearing up and feeling rising anger. 

Now let's be clear: I'm not blaming teachers. I'm blaming systems.

    "All organizations are perfectly designed to get the results they get!"
    W. Edwards Deming

When schools are rated on attendance and GCSE results and not much else... that's what they produce: good attendance and GCSEs for most pupils. (while the numbers of excluded and those with SEND who drop out keep growing...)

Well there's not much we can do about school systems (well - voting helps!) but hopefully we can provide something where these kids can learn without pressure. Learn for the sake of it being fun to learn stuff. 



